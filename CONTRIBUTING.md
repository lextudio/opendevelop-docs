# Contributing

Thanks for helping to improve the OpenDevelop extensibility documentation and samples.

- **Wrong, unclear or missing documentation:** open an issue or a pull request here.
- **Bugs in the API, or features it lacks:** report them in
  [lextudio/OpenDevelop](https://github.com/lextudio/OpenDevelop/issues/new/choose), where the code is.
- **Your own extension:** this repository is not the place to publish it. See
  [Packaging and publishing](docs/publishing.md).

## Guides

The guides are the Markdown files in `docs/`. Write short sentences in plain English, and explain one task at a time. Take code
from a sample, or compile it yourself first.

Write in your own words. Do not copy or adapt text from Microsoft Learn: its terms do not allow that. Links to it are fine.

## API reference

Do not edit `docs/reference/`. It is generated from the comments in the OpenDevelop source code, so a correction belongs in
[OpenDevelop](https://github.com/lextudio/OpenDevelop/tree/master/src/Main/Extensibility/OpenDevelop.Extensibility). To
generate it again from a checkout beside this one:

```bash
tools/generate-reference.sh ../OpenDevelop
```

## Samples

A sample shows one thing, is as small as possible, and builds without warnings. Add it to `samples/Samples.slnx`, to the table
in `README.md`, and to `tests/run-samples.py`. Then build and run the samples:

```bash
dotnet build samples/Samples.slnx
python3 tests/run-samples.py
```

A sample may be based on code from another project if its license permits that, such as the MIT-licensed
[microsoft/VSExtensibility](https://github.com/microsoft/VSExtensibility). Keep the copyright notice and the license text with
the sample, and say so in the pull request.

## License

By submitting a pull request, you confirm that you have the right to contribute its content and agree to license it under the
[MIT License](LICENSE).
