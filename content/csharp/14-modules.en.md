---
title: Modules and packages
level: intermediate
minutes: 20
summary: Namespaces and using directives, access modifiers public, internal and private, static classes for helpers, projects and assemblies, the .csproj file, and NuGet packages.
---

## Namespaces and using

A **namespace** groups related types and keeps names from clashing: `Shop.Money` and `Report.Money` can coexist. `using Shop;` lets you write `Money` instead of `Shop.Money`; `using M = Shop.Money;` creates an alias. New projects import common namespaces automatically (`System`, `System.Linq`, `System.Collections.Generic` and a few more), which is why most lessons need no `using` lines.

Each **project** (`.csproj`) compiles into an **assembly** (`.dll` or `.exe`). `public` types are visible to other assemblies, `internal` ones only inside their own, and `private` members only inside their type.

```xml
<!-- Shop.csproj -->
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net10.0</TargetFramework>
    <ImplicitUsings>enable</ImplicitUsings>
    <Nullable>enable</Nullable>
  </PropertyGroup>
  <ItemGroup>
    <PackageReference Include="Humanizer" Version="2.14.1" />
  </ItemGroup>
</Project>
```

```text
$ dotnet new console -n Shop
$ dotnet add package Humanizer      # NuGet package
$ dotnet run
```

`<Nullable>enable</Nullable>` turns on nullable reference types, so the compiler warns when a `string` might be `null`. **NuGet** is .NET's package registry; `dotnet add package` downloads a library and records it in the project file. The runner here compiles a single file without packages, so the example below keeps two namespaces in one file.

```csharp run
using Shop.Pricing;
using Fmt = Shop.Pricing.Money;

Console.WriteLine(Fmt.Rupiah(1_250_000));
Console.WriteLine(Fmt.Rupiah(-38_500));
Console.WriteLine(Report.Money.Rupiah(1_250_000));
Console.WriteLine(Tax.Add(10_000m));

namespace Shop.Pricing
{
    public static class Money
    {
        public static string Rupiah(long amount) =>
            (amount < 0 ? "-" : "") + "Rp" + Group(Math.Abs(amount));

        private static string Group(long n) => n.ToString("N0").Replace(',', '.');
    }

    internal static class Tax
    {
        internal const decimal Rate = 0.11m;
        public static decimal Add(decimal price) => price * (1 + Rate);
    }
}

namespace Report
{
    public static class Money
    {
        public static string Rupiah(long amount) => $"IDR {amount}";
    }
}
```
```output
Rp1.250.000
-Rp38.500
IDR 1250000
11100.00
```

`Group` is `private`, so only `Money` can call it; `Tax` is `internal`, usable anywhere in this assembly but not by other projects. A `static class` holds helpers and cannot be instantiated.

<!-- quiz -->
1. What does `using Shop.Pricing;` do?
   - [x] Lets you use its types without the namespace prefix
   - [ ] Copies the code
   - [ ] Downloads a package
   > It is only a name shortcut.
2. Who can use an `internal` class?
   - [x] Code in the same assembly (project)
   - [ ] Everyone
   - [ ] Only the class itself
   > public is visible to other assemblies.
3. How do you add a NuGet package to a project?
   - [x] `dotnet add package Name`
   - [ ] `using Name;` only
   - [ ] Copy the DLL into the folder
   > It updates the .csproj.
4. What does `<Nullable>enable</Nullable>` turn on?
   - [x] Warnings when a reference might be null
   - [ ] Nullable ints only
   - [ ] Garbage collection
   > string? then means "may be null".
<!-- /quiz -->
