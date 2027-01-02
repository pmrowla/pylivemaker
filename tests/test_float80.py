"""Tests for portable IEEE 754 80-bit extended precision float serialization."""

import math
import struct

import pytest

from livemaker.lpb import LMProject
from livemaker.lsb.core import Param, ParamType, decode_float80_le, encode_float80_le


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00", 0.0),
        (b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x80", -0.0),
        (b"\x00\x00\x00\x00\x00\x00\x00\x80\xff\x3f", 1.0),
        (b"\x00\x00\x00\x00\x00\x00\x00\x80\xff\xbf", -1.0),
        (b"\x00\x00\x00\x00\x00\x00\x00\xa0\x00\xc0", -2.5),
        (b"\x35\xc2\x68\x21\xa2\xda\x0f\xc9\x00\x40", math.pi),
    ],
)
def test_decode_known_vectors(raw, expected):
    result = decode_float80_le(raw)
    assert isinstance(result, float)
    assert result == expected
    assert math.copysign(1.0, result) == math.copysign(1.0, expected)


@pytest.mark.parametrize(
    "value",
    [
        0.0,
        -0.0,
        1.0,
        -1.0,
        2.5,
        -2.5,
        math.pi,
        1e-308,
        5e-324,
        1.7976931348623157e308,
    ],
)
def test_roundtrip_finite(value):
    encoded = encode_float80_le(value)
    assert len(encoded) == 10
    decoded = decode_float80_le(encoded)
    assert decoded == value
    assert math.copysign(1.0, decoded) == math.copysign(1.0, value)


def test_encode_known_vectors():
    assert encode_float80_le(0.0) == b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    assert encode_float80_le(-0.0) == b"\x00\x00\x00\x00\x00\x00\x00\x00\x00\x80"
    assert encode_float80_le(1.0) == b"\x00\x00\x00\x00\x00\x00\x00\x80\xff\x3f"
    assert encode_float80_le(-2.5) == b"\x00\x00\x00\x00\x00\x00\x00\xa0\x00\xc0"


def test_special_values():
    pos_inf = encode_float80_le(math.inf)
    neg_inf = encode_float80_le(-math.inf)
    nan_bytes = encode_float80_le(math.nan)

    assert decode_float80_le(pos_inf) == math.inf
    assert decode_float80_le(neg_inf) == -math.inf
    assert math.isnan(decode_float80_le(nan_bytes))

    # Subnormal float80 underflows cleanly to signed zero in float64
    subnormal = struct.pack("<QH", 1, 0)
    neg_subnormal = struct.pack("<QH", 1, 0x8000)
    assert decode_float80_le(subnormal) == 0.0
    assert math.copysign(1.0, decode_float80_le(subnormal)) == 1.0
    assert decode_float80_le(neg_subnormal) == 0.0
    assert math.copysign(1.0, decode_float80_le(neg_subnormal)) == -1.0

    # Overflow beyond float64 range clamps to signed infinity
    huge_pos = struct.pack("<QH", 0x8000000000000000, 16383 + 2000)
    huge_neg = struct.pack("<QH", 0x8000000000000000, 0x8000 | (16383 + 2000))
    assert decode_float80_le(huge_pos) == math.inf
    assert decode_float80_le(huge_neg) == -math.inf

    # Underflow beyond float64 subnormal range clamps to signed zero
    tiny_pos = struct.pack("<QH", 0x8000000000000000, 16383 - 2000)
    tiny_neg = struct.pack("<QH", 0x8000000000000000, 0x8000 | (16383 - 2000))
    assert decode_float80_le(tiny_pos) == 0.0
    assert math.copysign(1.0, decode_float80_le(tiny_pos)) == 1.0
    assert decode_float80_le(tiny_neg) == 0.0
    assert math.copysign(1.0, decode_float80_le(tiny_neg)) == -1.0


def test_decode_invalid_length():
    with pytest.raises(ValueError, match="Expected 10 bytes"):
        decode_float80_le(b"\x00" * 8)


def test_param_float_roundtrip():
    param = Param(1.25)
    assert param.type == ParamType.Float
    assert isinstance(param.value, float)

    s = Param._struct()
    raw = s.build({"type": "Float", "value": 1.25})
    assert raw == b"\x02" + encode_float80_le(1.25)

    parsed = s.parse(raw)
    assert parsed.type == "Float"
    assert isinstance(parsed.value, float)
    assert parsed.value == 1.25


def test_lpb_float_setting_roundtrip():
    proj = LMProject(
        system_settings=[
            {"name": "Volume", "type": "Float", "value": 0.75},
        ]
    )
    s = LMProject._struct()
    raw = s.build(proj)
    parsed = s.parse(raw)
    setting = parsed.system_settings[0]
    assert setting.type == "Float"
    assert isinstance(setting.value, float)
    assert setting.value == 0.75
