"""Build the reference from source without starting the application."""

project = "Agent Chat · Restack"
html_title = project
html_theme = "furo"
html_copy_source = False
html_show_sourcelink = False

extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon", "autoapi.extension"]
autoapi_generate_api_docs = False
autoapi_dirs = ["../../agent_chat/src"]
