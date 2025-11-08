# mlops
This repo is a part of my learning journey of MLOPs from the BS course.

NOTE: Before you start your journey with google cloud services. I would like to let you know that there are basically three ways to
manage/interact with google cloud services.
- Using GUI(Direct use of interface)
- Using Google Cloud SDK (this contains a lot of components example bq, gsutil etc)
- Using APIs(Programmatic way)

# Week 1
## Steps
- Setup the git repository
> Cloned the repo from the week1 assignment and download the data foler and keep it locally
I tained the model on the train_iris.csv and test on the test_v1.csv, now check 
- Configure DVC to use Google Cloud storage bucket as Remote storage
- DVC init
> `dvc init`
> `dvc add data`
> `git add <recommanded files>`
- Set the remote dvc
> `dvc remote add --default myremote gs://21f2000143-mlops-week2-ga-2-dvc-remote/week2`
- DVC push
> `dvc push`
- Git commit
- Git tag
Now modified the test data with v2
- Git commit
- Git tag
> `git tag -a "v2.0" -m "model with version2 test data"`

Now you can switch between tags and chekcout dvc to get the appropriate version of data