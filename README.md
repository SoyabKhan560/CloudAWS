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










git --version
tree --version

cd ~
mkdir shoaib-exam-practice
cd shoaib-exam-practice
mkdir src docs config backup
ls
pwd

touch library_info.txt
nano library_info.txt
cat library_info.txt
tree

git init
git config --global user.name "Shoaib Khan"
git config --global user.email "YOUR_EMAIL"
git config --list
git status
git add .
git status
git commit -m "Initial project setup"
git log --oneline

nano library_info.txt
git status
git diff
git add library_info.txt
git commit -m "Add project objective and description"
git log --oneline

git switch -c book-feature
git branch
git branch --show-current
touch src/book.txt
nano src/book.txt
git add src/book.txt
git commit -m "Add book management module"
git branch
git branch --show-current

git switch main
git merge book-feature
ls src
git log --oneline --graph --all

git switch -c library-update
nano library_info.txt
git add library_info.txt
git commit -m "Update project name in library branch"

git switch main
nano library_info.txt
git add library_info.txt
git commit -m "Update project name in main"

git merge library-update
git status
nano library_info.txt
git status
git add library_info.txt
git commit -m "Resolve merge conflict"

git status
git log --oneline --graph --all
git branch
git branch --show-current
tree
cat library_info.txt
ls src
```bash
pip install boto3
aws configure        # add your own access key; never commit it
python create.bucket.py
```
