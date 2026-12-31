#!/usr/bin/env bash
# Regenerates extensibility/reference from the API's source code in an OpenDevelop checkout.
#   scripts/generate-reference.sh [OpenDevelop checkout, default ../OpenDevelop]
# The sources are copied to artifacts/ and built there, so the checkout and its build output stay untouched.
set -euo pipefail
here="$(cd "$(dirname "$0")/.." && pwd)"
checkout="$(cd "${1:-$here/../OpenDevelop}" && pwd)"
dotnet="${DOTNET:-dotnet}"
source="$checkout/src/Main/Extensibility/OpenDevelop.Extensibility"
[[ -f "$source/OpenDevelop.Extensibility.csproj" ]] || { echo "No OpenDevelop.Extensibility in $checkout" >&2; exit 1; }
work="$here/artifacts/api"
rm -rf "$work"; mkdir -p "$work"
(cd "$source" && find . -name '*.cs' -not -path './bin/*' -not -path './obj/*' -print0 | tar -cf - --null -T -) | tar -xf - -C "$work"
cat > "$work/OpenDevelop.Extensibility.csproj" <<'XML'
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net11.0</TargetFramework>
    <Nullable>enable</Nullable>
    <GenerateDocumentationFile>true</GenerateDocumentationFile>
    <NoWarn>$(NoWarn);CS1591;ODEXT001;ODEXT002;ODEXT003</NoWarn>
    <OutputPath>out/</OutputPath>
    <AppendTargetFrameworkToOutputPath>false</AppendTargetFrameworkToOutputPath>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Microsoft.Extensions.DependencyInjection" Version="10.0.0" />
  </ItemGroup>
</Project>
XML
"$dotnet" build "$work/OpenDevelop.Extensibility.csproj" -v q --nologo
"$dotnet" run --project "$here/scripts/ApiReference" -- "$work/out/OpenDevelop.Extensibility.dll" "$here/extensibility/reference"
