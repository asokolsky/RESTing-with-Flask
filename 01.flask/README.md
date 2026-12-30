# Starting with Flask

In this section we will build a flask HelloWorld application.
It will have:

* a launcher
* a command line client

Here is the recommended way to start working on this:

```bash
alex@latitude:~$ cd Projects/RESTing-with-Flask
alex@latitude:~/Projects/RESTing-with-Flask$ code 01.flask
```

## Run in the virtual environment

Follow the [virtual environment setup](../00.prerequisites/README.md#virtual-environment-setup)
once before starting. From a terminal opened in `01.flask`, activate the
environment from the parent directory. The launcher uses `python3` from
your shell, so activate it in the client terminal as well.

```bash
source ../.venv/bin/activate
cd helloworld
python -c "import flask, requests"
```

If you use an editor, select the repository's `.venv/bin/python` interpreter
for this section.

## This Section Covers

Explore to see how to:

* create a simple flask app talking json to client(s)
* start flask app from an external python script (helloworld start)
* use python to talk to a REST server (helloworld get /)

Proceed to the [helloworld](helloworld) now.
