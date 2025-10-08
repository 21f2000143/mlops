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


## Setup DVC
- Initialize DVC in the repo
```dvc init```
> This will create a `.dvc` folder in the repo which will contain all the DVC related files.
- We will just start tracking the data folder as the first option in the table above.
```dvc add data/```
> This will create a `data.dvc` file in the repo which will contain the metadata of the data folder.
NOTE:
To track the changes with git, run:

        git add data.dvc .gitignore

To enable auto staging, run:

        dvc config core.autostage true

_Since at this point we want to track the data not the process of generating the data. So we will have use `git add` and `git commit` to keep a snapshot of the current state of the data_
- Run the below commands
``` git add .dvc data.dvc .dvcignore .gitignore ```
``` git commit -m "chore: initialize dvc and track data" ```
> This will commit the changes to the git repo.


## Train and Test
Now we will train the model and test it on the first validation set `v1` which will result into output data file.

- Training the model
```python train.py```
> This will train the model and save the model weights in `model.joblib` file.
- Create training stage in dvc as per second feature in the mentioned table above.
```dvc stage add -n train -d train.py -d data/raw/iris.csv -o model.joblib python train.py```
> This will create a `dvc.yaml` file in the repo which will contain the metadata of the training stage.
- Run git commands to track the changes
``` git add dvc.yaml gitignore ```
```git commit -m "Add training stage for iris model"```
- Testing the model
```python test.py```
- Create testing stage in dvc as per second feature in the mentioned table above.
```dvc stage add -n test -d test.py -d model.joblib -d data/v1/data.csv -o test_v1.csv python test.py```
> This will add the testing stage to the existing `dvc.yaml` file in the repo which will contain the metadata of the testing stage.
- Run git commands to track the changes
``` git add dvc.yaml gitignore ```
```git commit -m "Add testing stage for iris model"```
> This will generate the output file `test_v1.csv` which will contain the inference results on the validation set `v1`.

## Record the exact state of every stage
Now we will record the exact state of every stage in the pipeline using `dvc repro` command. This will create a `dvc.lock` file which will contain the exact state of every stage in the pipeline.
- Before that check the `dvc status` to see if everything is up to date.
```dvc status```
- Run the command
```dvc repro```
- Run git commands to track the changes
``` git add dvc.lock ```
```git commit -m "Record the exact state of every stage"```
- Now again run the command dvc status to see if everything is up to date.
```dvc status```

## Modify Data
Now in the test code we will change the validation set from `v1` to `v2` and run the test stage again.
NOTE: The output file name is still `test_v1.csv` as we are testing on the validation set `v2` but the output file name is not changed to keep the things simple. This will show you data versioning as change in the file

- Run the test code again
```python test.py```

- Now since I have manually/intentionally changed the same `test_v1.csv` file so that we can see the difference in the output file.

- Check the status of the dvc stages
```dvc status```
> You will see that the test stage is out of date as we have changed the input data
- We will commit the changes just to update the result of the existing test stage.
```dvc commit test```
NOTE: It will prompt "dependencies ['test.py'] and outputs ['test_v1.csv'] of stage: 'test' changed. Are you sure you want to commit it? [y/n]". Type `y` and hit enter. As we have copy of the previous lock file. 
- Run git commands to track the changes
``` git add dvc.lock```
```git commit -m "Updated test_v1.csv after rerunning test.py manually"```


Now you have data version and process generated data version.

## View the history of data and model
NOTE: The current version of `test_v1.csv` file 50 rows of data.
- Switch to previous git version using the commit hash so that we get the corresponding dvc.lock file
```git checkout 3137f25b23aa0a6e58439e9d41189c84b5b5ece7```
- Run the command to get the previous version of the data and model
```dvc checkout```
> You will see that the `test_v1.csv` file is changed to the previous version with 102 rows.
- You can switch back to the latest version using
```git checkout main```
```dvc checkout```
> You will see that the `test_v1.csv` file is changed to the latest version with 50 rows.

- Check the status of the dvc stages
```dvc status```
> You will see that everything is up to date.

## Add Remote Storage
You will GCS bucket as remote storage to store the data and model files.
> NOTE: For simplicity, I have kept the gcs bucket public. Now it won't ask for authentication. But in real scenario, you need to authenticate using `gcloud auth login` command.
- Add remote storage
```dvc remote add -d mygcsremote gs://21f2000143-mlops-week2-ga-2-dvc-remote/week2```

> You will see 
"""[core]
    remote = mygcsremote
['remote "mygcsremote"']
    url = gs://21f2000143-mlops-week2-ga-2-dvc-remote/week2
"""
in the `.dvc/config` file.
- Check the remote storage
```dvc remote list```

> NOTE: This requires dvc[gs] to be installed.
```pip install dvc[gs]```
- Push the data and model files to remote storage
```dvc push```

> 🥳 Boom! Your data and model files are now safely stored in the GCS bucket.

> NOTE: You can check if your remote and cache are in sync using
```dvc status -c```
> You will see "Cache and remote 'mygcsremote' are in sync." message.

