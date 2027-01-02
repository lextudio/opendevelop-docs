# Google Cloud

The Google Cloud AddIn shows the state of the Google Cloud command line tool (`gcloud`), lists your Cloud Run services and
their logs, and deploys a project to Cloud Run. It is a front end for `gcloud`: it does not contain it, and it never asks for
or stores a password or a token.

> **New and preview.** The AddIn is part of release `v6.0.2` of [opendevelop-addins](https://github.com/lextudio/opendevelop-addins)
> and works with OpenDevelop 6.0.0 and later. Install it from the **AddIn Manager**, as [Extra AddIns](extra-addins.md) describes.

## What you need first {#what-you-need-first}

- The [Google Cloud CLI](https://cloud.google.com/sdk/docs/install). The AddIn looks for `gcloud` in `PATH` and in the usual
  install folders.
- A Google Cloud project with billing turned on, to list or deploy services. Cloud Run is a billed service, even when the use
  stays inside the free quota.
- For deploying, the **Cloud Run Admin API** enabled in that project, and a project you have opened as a trusted folder.

## Tell OpenDevelop where gcloud is {#tell-opendevelop-where-gcloud-is}

If `gcloud` is installed somewhere the AddIn does not look, choose it under **Tools > Options > Tools > Google Cloud**. The
page shows what the automatic search finds. Leave the box empty to use that. A file you choose is used alone: if it does not
exist, the Google Cloud window says so instead of using another `gcloud`.

## Look at your services {#look-at-your-services}

With OpenDevelop 6.0.2 and earlier, the window can show an old hint when you open it for the first time. OpenDevelop 6.0.3 corrects this.

1. Choose **Tools > Google Cloud...**. The window shows the `gcloud` version, the account, the project, the region and whether
   Application Default Credentials exist.
2. If there is no account, choose **Sign In (gcloud)...**. It runs `gcloud auth login` in the **Terminal** pad, and you sign in
   in the browser as `gcloud` asks.
3. The list shows the Cloud Run services of the project. Select one to see its URL, readiness and latest revision, and use
   **Logs** to print its latest log lines in the **Output** window, or **Copy URL**.

When `gcloud` reports an error, such as a missing permission or an API that is not enabled, the window shows its message at
the bottom.

## Deploy a project {#deploy-a-project}

Select a project in the **Projects** pad and choose **Tools > Deploy to Cloud Run...**. The AddIn asks for a service name and a
region, shows the exact `gcloud run deploy` command, and runs it in the **Terminal** pad after you confirm. Answer
`gcloud`'s own questions there, such as whether to allow unauthenticated requests. The AddIn does not see the result: choose
**Refresh** in the Google Cloud window afterwards.

There is also a **Cloud Run Web** project template for an ASP.NET Core minimal API that listens on the port Cloud Run provides.

## What was tried {#what-was-tried}

The window, the services list, the logs and the error line were tried in OpenDevelop 6.0 on macOS with a stand-in for
`gcloud` that gives fixed answers. The parsing of `gcloud` 596.0.0's real output was checked against a real `gcloud`, signed
in to a project, and a real Cloud Run service was listed and its logs read with the same commands. **Deploy to Cloud Run...**
was not run against Google Cloud from the IDE. Windows and Linux were not tried.
