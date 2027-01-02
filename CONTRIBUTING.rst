.. highlight:: shell

============
Contributing
============

Contributions are welcome, and they are greatly appreciated! Every little bit
helps, and credit will always be given.

You can contribute in many ways:

LLM / AI Policy
---------------

- No LLMs for comments issues / PRs / discussions, including translation.
- PRs containing LLM generated code (including any and all code written with coding agent assistance) will be considered, but new PRs and all comments on PRs (including code reviews) must be written by a human.
- PRs containing LLM generated code must clearly state the use of LLMs and/or coding agents.
- PRs that appear to conflict with this policy will be rejected without further discussion.

English is encouraged, but not required.
You are welcome to post in your native language and rely on others to have their own translation tools of choice to interpret your words.

Types of Contributions
----------------------

Report Bugs
~~~~~~~~~~~

Report bugs at https://github.com/pmrowla/pylivemaker/issues.

If you are reporting a bug, please include:

* Your operating system name and version.
* Any details about your local setup that might be helpful in troubleshooting.
* Detailed steps to reproduce the bug.

Fix Bugs
~~~~~~~~

Look through the GitHub issues for bugs. Anything tagged with "bug" and "help
wanted" is open to whoever wants to implement it.

Implement Features
~~~~~~~~~~~~~~~~~~

Look through the GitHub issues for features. Anything tagged with "enhancement"
and "help wanted" is open to whoever wants to implement it.

Write Documentation
~~~~~~~~~~~~~~~~~~~

pylivemaker could always use more documentation, whether as part of the
official pylivemaker docs, in docstrings, or even on the web in blog posts,
articles, and such.

Submit Feedback
~~~~~~~~~~~~~~~

The best way to send feedback is to file an issue at https://github.com/pmrowla/pylivemaker/issues.

If you are proposing a feature:

* Explain in detail how it would work.
* Keep the scope as narrow as possible, to make it easier to implement.
* Remember that this is a volunteer-driven project, and that contributions
  are welcome :)

Get Started!
------------

Ready to contribute? Here's how to set up `pylivemaker` for local development.

1. Fork the `pylivemaker` repo on GitHub.
2. Clone your fork locally::

    $ git clone git@github.com:your_name_here/pylivemaker.git

3. Install your local copy into a virtualenv. Assuming you have virtualenvwrapper installed, this is how you set up your fork for local development::

    $ mkvirtualenv pylivemaker
    $ cd pylivemaker/
    $ pip install -e ".[test,docs]"
    $ pip install -r requirements_dev.txt
    $ pre-commit install

4. Create a branch for local development::

    $ git checkout -b name-of-your-bugfix-or-feature

   Now you can make your changes locally.

5. When you're done making changes, check that your changes pass flake8 and the
   tests::

    $ pre-commit run --all-files
    $ pytest

6. Commit your changes and push your branch to GitHub::

    $ git add .
    $ git commit -m "Your detailed description of your changes."
    $ git push origin name-of-your-bugfix-or-feature

7. Submit a pull request through the GitHub website.

Coding Style
------------

Follow PEP8 standards whenever possible, with the following exceptions:

* Max line length is 119
* PascalCase variable and type names can be used as needed to match LiveMaker's naming conventions.

Pull Request Guidelines
-----------------------

Before you submit a pull request, check that it meets these guidelines:

1. Agents are prohibited from opening pull requests.
2. The pull request should include tests.
3. If the pull request adds functionality, the docs should be updated. Put
   your new functionality into a function with a docstring, and add the
   feature to the list in README.rst.
4. The pull request should work for Python 3.11 and later and for PyPy.

Tips
----

To run a subset of tests::

$ pytest tests.test_pylivemaker


Deploying
---------

A reminder for the maintainers on how to deploy.
Make sure all your changes are committed (including an entry in HISTORY.rst).
Then use the GitHub release functionality to generate a new tag and release.
