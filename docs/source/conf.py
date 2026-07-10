project = 'IRIS'
copyright = '2026, Enfield Lab at BC Cancer Research Institute (BCCRI)'
author = 'Willie Wu'
release = '0.1'
html_title = "IRIS"
html_show_sourcelink = False
html_show_sphinx = False
html_show_copyright = True

extensions = [
    'myst_parser',
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    "sphinx.ext.autosummary",
    "sphinx_design",
]

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

root_doc = "index"

templates_path = ['_templates']
exclude_patterns = []

html_theme = "furo"

# html_theme = "pydata_sphinx_theme"
# html_theme_options = {
#     # Add your GitHub repository URL
#     "github_url": "https://github.com/YOUR_ORG/iris",
    
#     # Set the default mode to match the IRIS UI's dark theme (#1f232b)
#     "default_mode": "dark",
    
#     # Collapse navigation below level 2 to keep the left sidebar clean
#     "show_nav_level": 2,
#     "navigation_depth": 3,
    
#     # Add a search bar and theme toggle to the header
#     "navbar_end": ["theme-switcher", "navbar-icon-links"],
    
#     # Optional: Add a logo (place the image in docs/source/_static/)
#     # "logo": {
#     #     "image_light": "_static/iris_logo_light.png",
#     #     "image_dark": "_static/iris_logo_dark.png",
#     # }
# }

html_static_path = ['_static']

html_css_files = [
    'custom.css',
]