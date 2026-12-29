# OpenWharf {#openwharf}

OpenWharf manages containers. It is the Container Manager add-in of OpenDevelop on its own, without the IDE. Read
[Standalone tools](README.md) first for what state it is in: it was built and tried on macOS with Apple silicon only, and
nothing is downloadable yet.

## What you can do {#what-you-can-do}

- See and manage containers, images, volumes and networks.
- See how much space they use, and clean up what you no longer need.
- Open a folder with Dockerfile and Compose files and edit them in the code editor. The editor takes the same file names as
  [the IDE](../manual/dockerfile.md#which-files).
- Follow the lines of a Dockerfile or Compose file to the images and containers that they name. This is done with CodeLens above
  the lines.

## What it does not have {#what-it-does-not-have}

OpenWharf shows only the windows that these jobs need: the editor, the folder view, a terminal, options and themes. There are
no projects, no builds and no debugger.

## Not tried {#not-tried}

- Windows and Linux.
- How it behaves with a container engine other than the one that I used. This page does not name a requirement yet.

## See also {#see-also}

- [Dockerfile highlighting and completion](../manual/dockerfile.md): the same editor support inside the IDE.
