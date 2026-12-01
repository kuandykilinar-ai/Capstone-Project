# Test Report

## Test Environment

- ASP.NET Core .NET 10
- Project: `Capstone Project/Capstone Project.csproj`
- Configuration: Development and Production

## Test Scenarios

| ID | Scenario | Steps | Expected Result | Status |
|---|---|---|---|---|
| T01 | Start in Development | Run with `ASPNETCORE_ENVIRONMENT=Development` | Home page opens; Developer Exception Page is available | Pending smoke test |
| T02 | Start in Production | Run with `ASPNETCORE_ENVIRONMENT=Production` | Home page opens; detailed exceptions are hidden | Pass |
| T03 | HTTPS redirect | Open HTTP URL | Request redirects to HTTPS when configured | Configured; HTTP-only smoke URL did not test redirect |
| T04 | Home page | Open `/` | Home view renders successfully | Pass (HTTP 200) |
| T05 | Privacy page | Open `/Home/Privacy` | Privacy view renders successfully | Pass (HTTP 200) |
| T06 | Static asset | Open a CSS or JavaScript file under `wwwroot` | Asset is returned successfully | Pass (`/css/site.css`, HTTP 200) |
| T07 | Missing route | Open `/NotFoundPage` | Application handles the route consistently | Pass (HTTP 404) |
| T08 | Invalid state | Trigger the Error action | Error view renders without stack trace in Production | Pending explicit trigger |
| T09 | Release build | Run `dotnet build -c Release` | Build completes without warnings or errors | Pass |
| T10 | Release publish | Run `dotnet publish -c Release -o ./publish` | Publish folder contains a runnable application | Pass |
| T11 | Published app smoke test | Start the publish output in a clean directory | Home and Privacy pages open successfully | Pass |
| T12 | Secret check | Search source and Git history | No credentials or real connection strings are present | Pass |

## Existing Application Gap

The current workspace is a baseline MVC project and does not contain registration, login, role, CRUD, search, pagination, or file-upload functionality. Those PDF scenarios require implementation or a separate completed project before they can be executed.

## Bug and Issue Log

No reproducible application defects were found in the baseline source review. The Production exception configuration was made explicit so Development and Production behavior are unambiguous.

## Execution Commands

```powershell
C:\Program Files\dotnet\dotnet.exe build "Capstone Project\Capstone Project.csproj" -c Release
C:\Program Files\dotnet\dotnet.exe publish "Capstone Project\Capstone Project.csproj" -c Release -o .\publish
```
