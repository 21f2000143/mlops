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
> Go to Vertex AI Dashboard, then Workbench and create a jupyterlab notebook Instance.
- Store Training Data in Google Storage Bucket 
> The dataset file you can upload manually using console(GUI) `https://console.cloud.google.com/storage/`
- Fetch the data from Google Storage Bucket and Successfully execute the IRIS Machine Learning Training Pipeline
> Use the gs URI to access the data file, just the way you access the local csv file. Which you can get using the console, just go to the file in your bucket and click on the three dots you will see the gs URI.
- Store the Output artifacts(Models, logs, etc) in Google cloud storage bucket with folders organized by their training execution timestamp
> It is just the scripting, the python code
```python
# Generate unique folder for each training run using timestamp
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
RUN_DIR = f"{BUCKET_URI}/{timestamp}" # For each run, it will create a unique directory to save model and it's artifects.
```
- Create a new script for inference and run the inference on eval set after fetching the models from GCS Output Artifacts Bucket
> Use the sklearn library for the ml task
NOTE: Since I don't to save locally so I used stream downloads and uploads which directly read and upload from main memory

```python
def upload_blob_from_stream(bucket_name, file_obj, destination_blob_name):
    """Uploads bytes from a stream or other file-like object to a blob."""
    # The ID of your GCS bucket
    # bucket_name = "your-bucket-name"

    # The stream or file (file-like object) from which to read
    # import io
    # file_obj = io.BytesIO()
    # file_obj.write(b"This is test data.")

    # The desired name of the uploaded GCS object (blob)
    # destination_blob_name = "storage-object-name"

    # Construct a client-side representation of the blob.
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)

    # Rewind the stream to the beginning. This step can be omitted if the input
    # stream will always be at a correct position.
    file_obj.seek(0)

    # Upload data from the stream to your bucket.
    blob.upload_from_file(file_obj)

    print(
        f"Stream data uploaded to {destination_blob_name} in bucket {bucket_name}."
    )
    
import joblib
import io

destination_blob_name = f'{MODEL_ARTIFACT_DIR}/model.joblib'

# Serialize model to bytes in memory
model_bytes = io.BytesIO()
joblib.dump(mod_dt, model_bytes)

upload_blob_from_stream(BUCKET_NAME, model_bytes, destination_blob_name)
```

```python
def upload_blob_from_stream(bucket_name, file_obj, destination_blob_name):
    """Uploads bytes from a stream or other file-like object to a blob."""
    # The ID of your GCS bucket
    # bucket_name = "your-bucket-name"

    # The stream or file (file-like object) from which to read
    # import io
    # file_obj = io.BytesIO()
    # file_obj.write(b"This is test data.")

    # The desired name of the uploaded GCS object (blob)
    # destination_blob_name = "storage-object-name"

    # Construct a client-side representation of the blob.
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(destination_blob_name)

    # Rewind the stream to the beginning. This step can be omitted if the input
    # stream will always be at a correct position.
    file_obj.seek(0)

    # Upload data from the stream to your bucket.
    blob.upload_from_file(file_obj)

    print(
        f"Stream data uploaded to {destination_blob_name} in bucket {bucket_name}."
    )
```