# Capstone Project

ASP.NET Core MVC project prepared for local testing and production publication.

## Requirements

- .NET 10 SDK
- Visual Studio 2026 or the dotnet CLI

## Run locally

```powershell
cd "D:\VS C#\Capstone Project"
C:\Program Files\dotnet\dotnet.exe run --project "Capstone Project\Capstone Project.csproj"
```

Open the HTTPS URL printed in the terminal.

## Environment configuration

- `appsettings.json` contains non-sensitive defaults.
- `appsettings.Development.json` is used in Development.
- `appsettings.Production.json` contains non-sensitive Production defaults.
- Connection strings and secrets must not be stored in source control.
- Use environment variables or a secret manager for sensitive values.

Example environment variable format:

```powershell
$env:ConnectionStrings__DefaultConnection = "Server=...;Database=...;Trusted_Connection=True;"
```

Do not commit real credentials or connection strings.

## Publish

```powershell
C:\Program Files\dotnet\dotnet.exe publish "Capstone Project\Capstone Project.csproj" -c Release -o .\publish
```

Before publication:

1. Create a database backup.
2. Review and apply pending migrations.
3. Configure Production environment variables and HTTPS.
4. Test the Release output in a clean environment.
5. Keep a rollback copy and rollback plan.

## Production behavior

- Developer exception details are enabled only in Development.
- Production uses `/Home/Error`, HSTS, and HTTPS redirection.
- Secrets remain outside source control.
