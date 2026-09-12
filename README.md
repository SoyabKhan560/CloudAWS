# AWS S3 with boto3

Small Python scripts I wrote while learning Amazon S3 with the AWS SDK for Python (boto3).

## What the scripts do

| Script | What it does |
|---|---|
| `create.bucket.py`, `Create _bucket.py` | Create a new S3 bucket |
| `check.name.py` | List all buckets in the account |
| `check.object.py` | List the objects inside a bucket |
| `check.size.py` | Read an object's size with `head_object` |
| `firstcode.py`, `create.object.py`, `inside.object.py`, `upload.txt.py` | Upload text objects into a bucket |

## Tech

- Python
- boto3
- Amazon S3

## Run

```bash
pip install boto3
aws configure        # add your own access key; never commit it
python create.bucket.py
```
