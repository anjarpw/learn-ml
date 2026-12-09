# learn-ml

A free, open reading series on the maths and code behind machine learning, built from the ground up.

Each chapter comes in two halves:

- **Theory**: ideas worked out by hand with small numbers, pictures and exercises. No code, so you can follow along with pen and paper.
- **Implementation**: runnable Python scripts that repeat the same examples, so you can check every number and then change it to see what happens.

New chapters are added regularly. Coming up next: **calculus** and **stochastic gradient descent (SGD)**.

You are welcome to read it, run the sample code and tell me what works and what doesn't. Feedback, corrections and questions are all appreciated: open an [issue](https://github.com/anjarpw/learn-ml/issues) or a pull request.

## Chapters

Not everyone needs every chapter. Use the guide under each one to decide how much time to spend there:

- **Skip**: you already know this material. Move on to the next chapter.
- **Read through**: read the worked examples and check them against the code. Run each script and confirm it gives the same numbers you followed by hand. Dip into the theory pages only where an example surprises you.
- **Study**: work through everything in order: the theory pages, every worked example with pen and paper (including the exercises), then the code, changing numbers until it all clicks.

| # | Chapter | What it covers |
|---|---------|----------------|
| 00 | [Python basics](00-python/) | Enough Python to read and run every script in this series |
| 01 | [Matrices](01-matrix/01-01-theory/README.md) | Vectors and matrices, matrix operations, eigenvectors and the SVD |
| 02 | [Probability and statistics](02-statistic/02-01-theory/README.md) | Bayes' theorem, expectation, the Gaussian, binomial and Poisson distributions, skewness and kurtosis, confidence intervals, hypothesis testing, t-tests, chi-square, ANOVA, correlation, linear regression, exploratory data analysis |
| 03 | Calculus *(coming soon)* | Derivatives, the chain rule and gradients |
| 04 | Stochastic gradient descent *(coming soon)* | How a model learns by following the gradient downhill |

### 00 · Python basics

`print`, functions, control flow, lists, files and the `with` statement, one small script per topic.
[Start here →](00-python/)

- **Skip if** you already write Python comfortably.
- **Read through if** you program well in another language (JavaScript, Go, Java, C#...). Read each example script, run it, and check the output matches what you expect; note where Python's syntax and idioms differ from what you know.
- **Study if** you have never written code before. Go through every script in order, run it, and change it until each line makes sense.

### 01 · Matrices

What a matrix is, solving two equations at once, matrix operations, inverses, eigenvalues and eigenvectors, and singular value decomposition.
[Theory](01-matrix/01-01-theory/README.md) · [Library (NumPy)](01-matrix/01-02-lib/README.md) · [Implementation](01-matrix/01-03-implementation/README.md)

- **Skip if** you are strong in maths or studied it at university.
- **Read through if** you have a STEM background and just need a refresher on linear algebra. Read the worked examples on each theory page and check them against the matching `01-03` script.
- **Study if** you don't come from a STEM background. Start with *What is a matrix?*, take the pages in order, work each example by hand, then run the scripts.

### 02 · Probability and statistics

Updating beliefs with Bayes' theorem, expectation and variance, the three distributions that appear everywhere in ML, describing a distribution's shape, and how sure you can be about an estimate. Every topic has three worked case studies with real-looking data.
[Theory](02-statistic/02-01-theory/README.md) · [Library reference](02-statistic/02-02-lib/README.md) · [Implementation](02-statistic/02-03-implementation/README.md)

- **Skip if** you have taken a university course in probability or statistics and use it regularly.
- **Read through if** you met these ideas once (school, a STEM degree) but terms like *posterior*, *variance* or *confidence interval* feel rusty. Read the e1 to e3 case studies for each topic and check them against the matching `02-03` scripts.
- **Study if** probability is new to you, or you have used statistics only through a tool without knowing what it computes. Read each theory page, work its three case studies by hand, then run and modify the scripts.

### 03 · Calculus *(coming soon)*

Derivatives, partial derivatives, the chain rule and gradients: the maths that tells a model which way to adjust.

### 04 · Stochastic gradient descent *(coming soon)*

How models actually learn: a loss function, its gradient, and taking small steps downhill, one batch of data at a time.

## How each chapter is organized

Folders and files are numbered so they sort in reading order. Inside a chapter `NN-topic/`:

| Folder | What's in it |
|--------|--------------|
| `NN-01-theory/` | The concepts, worked by hand. Read the pages in order; each ends with a **Next** link. |
| `NN-02-lib/` | A short reference for the Python libraries the scripts use: the functions, their key parameters, and where they're used. |
| `NN-03-implementation/` | Runnable scripts that match the theory pages number for number, plus a README with each script's output. |

In the statistics chapter, every topic has three case studies, **e1**, **e2** and **e3**. Each one has a by-hand walkthrough in the theory folder (read it first) and a matching script in the implementation folder (e.g. `02-03-03-e1.py`). Their input data lives as small CSV files in `02-03-implementation/data/`, so you can open the data and see why the analysis fits it. Larger datasets are generated inside the script with a fixed random seed, so you get the same numbers every run.

The Python chapter is simpler: one runnable script per topic, all in `00-python/`.

## Quick setup

1. Install **Python 3.10 or newer** from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"** during setup.
2. Get the code:

   ```bash
   git clone https://github.com/anjarpw/learn-ml.git
   cd learn-ml
   ```

3. Install the libraries:

   ```bash
   python -m pip install numpy scipy matplotlib pandas seaborn
   ```

On Windows, if `python` isn't found, use `py` instead.

## Running a script

Open a terminal in the chapter's folder and run the script by name:

```bash
cd 02-statistic/02-03-implementation
python 02-03-03-e1.py
```

Scripts print their results to the terminal, and some also save or show a chart. Each implementation README lists what you should see, so you can compare. Then change a number and run it again: that's where most of the learning happens.

The [Python basics](00-python/) chapter has a step-by-step guide to opening a terminal and running scripts, if you've never done it before.
