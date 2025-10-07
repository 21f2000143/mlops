# mlops
This repo is a part of my learning journey of MLOPs from the BS course.


## Setup
- Clone the repo
```git clone git@github.com:21f2000143/mlops.git```
- Setup environment using conda
```conda env create -f environment.yaml```
> NOTE: Please delete the last path line in the environment.yaml file as it is specific to my system.
> 💡 The environment.yaml will install all the dependencies including the `dvc` package.

All set to go! 🚀

## DVC Demonstration
Before starting with DVC data versioning, We need to know our purpose of using DVC.

| Command          | Purpose                                                  | When to Use                                                            |
| ---------------- | -------------------------------------------------------- | ---------------------------------------------------------------------- |
| `dvc add <file>` | Start tracking a data file or model output directly      | When you just want DVC to version a data file (no pipeline logic)      |
| `dvc stage add`  | Define a pipeline stage (data → transformation → output) | When you want DVC to know *how* data is produced (for reproducibility) |


NOTE: We will be using `dvc stage add` command as we want to track the data and the process of generating the data.


