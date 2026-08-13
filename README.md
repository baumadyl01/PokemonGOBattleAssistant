# Pokémon GO Battle Assistant

This project was developed as part of the DAAI Summer School 2025. It supports **Pokémon GO** players by:

1. Predicting the outcome of a battle between two Pokémon using a trained machine learning model (Great League, 1500 CP).
2. Identifying a Pokémon from a photo using deep learning image classification.

## Features

### Battle Predictor (`App_GUI.py`)
Select your Pokémon and an opponent's Pokémon (including moveset) and get the predicted win probability, powered by a CatBoost model trained on simulated Great League battles (see `modelling/models/cat_boost`).

### Pokémon Image Identifier (`pages/Pokemon_Image_Identifier.py`)
Upload a photo of a Pokémon and have it classified by one of the trained image classification models (CNN, EfficientNetB0, or a baseline CNN — see `deployment/image_classification`).

## Getting Started

1. Set up the conda environment (see below).
2. Run the app from the project root:
   ```sh
   $ streamlit run App_GUI.py
   ```
3. Open the printed local URL in your browser. The Image Identifier page is available in the sidebar.

## Project Organisation
According to [Is It Ops That Make Data Science Scientific? Archives of Data Science, Series A, vol 8, p. 12, 2022.](https://publikationen.bibliothek.kit.edu/1000150238/152958955)

![The Data Science Process](docs/pics/dsprocess.png)

Code and configurations used in the different project phases are stored in the subfolders:

* `data_acquisition` — scraping, cleaning and preparing the Pokémon battle and image datasets
* `eda` — exploratory data analysis
* `modelling` — training and evaluation of the battle-outcome prediction models (CatBoost, random forest, gradient boosting, LightGBM)
* `deployment/image_classification` — training and evaluation of the image classification models (CNN, EfficientNetB0, baseline CNN)
* `simulator` — Great League battle simulation used to generate training data and labels
* `pages` — additional Streamlit pages for the app

Templates for the documentation artefacts from the different project phases are provided in the subfolder `docs` in the form of a Quarto project:

* Project charta
* Data report
* Modelling report
* Evaluation decision log

See section `Quarto Setup and Usage` for instructions on how to build and serve the documentation website from the individual reports using Quarto.

Simple Markdown templates are provided as an alternative in `docs/md-templates`.

## Python Environment Setup and Management
**Install** conda environment:
```sh
$ conda env create -f conda.yml
```
**Update** the environment with new packages/versions:
1. modify `conda.yml`
2. run `conda env update`:
```sh
$ conda env update --name pokemon_go_battle_assistant --file conda.yml --prune
```
`prune` uninstalls dependencies which were removed from conda.yml

**Use** environment:
before working on the project always make sure you have the environment activated:
```sh
$ conda activate pokemon_go_battle_assistant
```

**Check the version** of a specific package (e.g. `html5lib`) in the environment:
```sh
$ conda list html5lib
```

**Export** an environment file across platforms:
Include only the packages that were specifically installed. Dependencies will be resolved upon installation
```sh
$ conda env export --from-history > conda.yml
```

**List** all installed environments:
From the base environment run
```sh
$ conda info --envs
```

**Remove** environment:
```sh
$ conda env remove -n pokemon_go_battle_assistant
```

See the complete documentation on [managing conda-environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html).

## Runtime Configuration with Environment Variables
Environment variables are specified in a `.env` file, which is never committed into version control, as it may contain secrets. The repo contains `.env.template` to demonstrate how environment variables are specified.

Create a local copy of `.env.template` in the project root folder — the easiest way is to rename it to `.env`.

The content of the `.env` file is read using the `python-dotenv` package:
```python
import os
from dotenv import load_dotenv
```

`load_dotenv` reads the `.env` file and sets the environment variables:

```python
load_dotenv()
```

which can then be accessed (assuming the file contains a line `SAMPLE_VAR=<some value>`):

```python
os.environ['SAMPLE_VAR']
```

## Quarto Setup and Usage
If Quarto is used to build a documentation website as described in the preceding section (Project Organisation), then you need to:

1. [Install Quarto](https://quarto.org/docs/get-started/)
2. Optional: [Quarto extension for VS Code](https://marketplace.visualstudio.com/items?itemName=quarto.quarto)
3. Adapt the configuration file `docs/_quarto.yml` as needed.
4. Build the website by running `quarto render` from the `docs` subfolder. This will push all files into the `docs/build` subfolder.
5. Check the website locally by opening `docs/build/index.html` in a browser.

If you would like to use GitHub Pages to serve the documentation website, while avoiding pushing the rendered files into the repo (which makes very ugly diffs) and executing embedded code blocks only locally, the initial setup (only needed once) of the GitHub Action is according to https://quarto.org/docs/publishing/github-pages.html#github-action as follows:

1. Add
    ```yaml
        execute:
            freeze: auto
    ```
    to the `_quarto.yml` file
2. Execute `quarto render` from the `docs` folder
3. Run `quarto publish gh-pages` (generates and pushes a branch called `gh-pages`)
4. Make sure that GitHub Pages is configured to serve the root of the `gh-pages` branch
5. Add the definition of the action `.github/workflows/publish.yml` (see below)
6. Check all of the newly created files (including the `_freeze` directory) into the `main` branch of the repository
7. `docs/build` is excluded by `.gitignore`
8. Push to `main`

`.github/workflows/publish.yml`:
```yaml
on:
  workflow_dispatch:
  push:
    branches: main

name: Quarto Publish

jobs:
  build-deploy:
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Install librsvg
        run: sudo apt-get install librsvg2-bin

      - name: Set up Quarto
        uses: quarto-dev/quarto-actions/setup@v2
        with:
          tinytex: true

      - name: Render and Publish
        uses: quarto-dev/quarto-actions/publish@v2
        with:
          target: gh-pages
          path: docs
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

From now on, every update just needs:

1. Build the website by running `quarto render` from the `docs` subfolder. This pushes the rendered files into `docs/build` (not checked into the repository via `.gitignore`) and computations into `docs/_freeze` (checked in so that GitHub Action runners do not need Python).
2. Check the website locally by opening `docs/build/index.html`.
3. Push all updated files into the `main` branch. This triggers a GitHub Action that:
    - pushes an update to the `gh-pages` branch
    - renders and publishes the site to `https://<your user handle>.github.io/pokemon_go_battle_assistant/`

## Data Sources

- **Battle Simulations**: [pvpoke.com](https://pvpoke.com/)
- **Pokémon Images**: Web image search using `duckduckgo_search`

## Further Information
* ["About READMEs" on GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
* [Python Dev Guide](refs/python_dev_guide.md)
