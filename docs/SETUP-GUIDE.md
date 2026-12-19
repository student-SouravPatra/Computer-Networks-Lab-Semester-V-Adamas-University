# Setup Guide | ADAMAS UNIVERSITY

## Python 3

Install Python 3 from the [official Python website](https://www.python.org/downloads/) or your operating system package manager. Ensure `python --version` works in a terminal.

On Windows:

```powershell
python --version
python -m pip --version
```

The laboratory socket programs use only the Python standard library and do not require third-party packages.

## Visual Studio Code

Install [Visual Studio Code](https://code.visualstudio.com/) and optionally the Microsoft Python extension.

Open the repository:

```powershell
code D:\cn
```

Do not create a virtual environment solely for these standard-library programs.

## Cisco Packet Tracer

Cisco Packet Tracer is available through Cisco Networking Academy access as described on the [official site](https://www.netacad.com/courses/packet-tracer). Packet Tracer is only needed for Experiments 2 and 4.

If it is not installed, the repository still provides the assignment PDFs and extracted diagrams.

## Windows PowerShell

Check Python:

```powershell
python --version
```

Check a port before starting a TCP or UDP server:

```powershell
Get-NetTCPConnection -LocalPort 5000 -ErrorAction SilentlyContinue
Get-NetTCPConnection -LocalPort 12345 -ErrorAction SilentlyContinue
Get-NetUDPEndpoint -LocalPort 12345 -ErrorAction SilentlyContinue
```

Do not stop unrelated processes occupying ports.

## Windows Command Prompt

Run Python programs with:

```bat
python server.py
python udp_server.py
```

Use two terminal windows for client/server tests.

## Linux Terminal

Check Python:

```bash
python3 --version
```

Run:

```bash
python3 server.py
python3 udp_server.py
```

Check local listener processes where permitted:

```bash
ss -tlnp
ss -uln
```

Do not terminate another user's or unrelated process.

## Cloning

After the repository is published:

```powershell
git clone https://github.com/student-SouravPatra/Computer-Networks-Lab-Semester-V-Adamas-University.git
cd Computer-Networks-Lab-Semester-V-Adamas-University
```

## TCP Test

Terminal 1:

```powershell
cd .\experiments\05-tcp-client-server
python server.py
```

Terminal 2:

```powershell
cd .\experiments\05-tcp-client-server
python client.py
```

## UDP Test

Terminal 1:

```powershell
cd .\experiments\06-udp-echo-server
python udp_server.py
```

Terminal 2:

```powershell
cd .\experiments\06-udp-echo-server
python udp_client.py
```

## Syntax and Import Validation

From the repository root:

```powershell
python -m compileall -q .\experiments
python -c "import socket"
```

The socket programs use localhost only. Redact machine names, MAC addresses, and private addresses before sharing captured output.
