# OpenAvalon showcase for the website

This is an adaptation of `samples/XsgApp/Ui` and the `PhoneHello` platform heads in the
[OpenAvalon repository](https://github.com/lextudio/openavalon). The shared XAML view is redesigned as a responsive wellness dashboard with charts and basic input controls. All values are
synthetic demonstration data; the check-in feedback lasts only for the current session. It was built with the published
`OpenAvalon.Sdk/12.0.0-preview.184` packages for the images used on this site.

Provide a NuGet source containing the aligned `12.0.0-preview.184` OpenAvalon packages, along with nuget.org. No
credentials should be committed here. The .NET SDK and the relevant iOS, Android and WebAssembly workloads are required.
From `App`, build one target at a time:

```sh
dotnet build -f net10.0-desktop
dotnet build -f net10.0-ios
dotnet build -f net10.0-android
dotnet build -f net11.0-browser -p:PhoneHelloBrowser=true
```

The screenshots document the application, not a promise that every platform has identical features. Platform-specific
SDK, browser and device requirements apply. The original source and its license are maintained in the OpenAvalon source
graph; consult its notices before redistributing derivative source or assets.

## Capture notes

The current poster uses this shared XAML view with the #184 packages. The macOS window is a native capture; the mobile
captures are from an iOS 26.5 simulator and an Android 15 arm64 emulator. The browser capture was taken from the
WebGPU canvas in the in-app browser. The artwork adds illustrative frames and scales the captures; it does not replace
the UI with mockups. `python3 ../make-poster.py` from the `App` directory rebuilds the poster after placing the four
captures under `public/openavalon/screenshots` (it requires `rsvg-convert`).

On the test workstation the iOS 27.3 workload required a newer Xcode, so the iOS capture used `net10.0-ios26.0`.
The #184 mobile heads needed the explicit `LibreWpfFont` item in this sample to bundle the Fluent symbol font. The iOS
simulator also logged Dawn WebGPU validation errors and showed incomplete rendering in some controls; the screenshot
records that result and should not be treated as an end-to-end compatibility certification. The Android build warned
that native libraries do not have 16 KB page alignment.
