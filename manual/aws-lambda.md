# AWS Lambda

The AWS Lambda AddIn shows the state of the AWS command line tool (`aws`), lists your Lambda functions and their logs, and
deploys a project to Lambda. It is a front end for `aws` and for `dotnet lambda`: it contains neither, and it never asks for or
stores a password, a key or a token.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.

## What you need first {#what-you-need-first}

- The [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html), signed in (for example with
  `aws sso login`) and with a default region. The AddIn looks for `aws` in `PATH` and in the usual install folders.
- For deploying, the **Amazon.Lambda.Tools** global tool (`dotnet tool install -g Amazon.Lambda.Tools`), an existing IAM role
  for the function, and a project you have opened as a trusted folder. Lambda is a billed service, even when the use stays
  inside the free quota.

## Tell OpenDevelop where aws is {#tell-opendevelop-where-aws-is}

If `aws` is installed somewhere the AddIn does not look, choose it under **Tools > Options > Tools > AWS Lambda**. The page
shows what the automatic search finds. A file you choose is used alone: if it does not exist, the window says so.

## Look at your functions {#look-at-your-functions}

1. Choose **Tools > AWS Lambda...**. The window shows the `aws` version, the account, the region and who you are signed in as.
2. If there is no identity, choose **Sign In (SSO)...**. It runs `aws sso login` in the **Terminal** pad.
3. The list shows the Lambda functions of the region. Select one to see its runtime, state, memory and ARN, use **Logs** to
   print the last hour of its log in the **Output** window, or **Copy ARN**.

When `aws` reports an error, such as a missing permission, the window shows its message at the bottom.

## Deploy a project {#deploy-a-project}

Select a project in the **Projects** pad and choose **Tools > Deploy to Lambda...**. The AddIn asks for a function name, a
region and the **name** of the IAM role (not its ARN), shows the exact `dotnet lambda deploy-function` command and the account
it will use, and runs it in the **Terminal** pad after you confirm. The AddIn does not create the role and does not see the
result: choose **Refresh** afterwards.

## What was tried {#what-was-tried}

The window, the function list, the logs and the error line were tried in OpenDevelop 6.0 on macOS with a stand-in for `aws`
that gives fixed answers. The output of the real `aws` and `dotnet lambda` was **not** checked: they were not installed on the
machine, so the parsing follows AWS's documentation. **Deploy to Lambda...** was not run against AWS. Windows and Linux were
not tried.
