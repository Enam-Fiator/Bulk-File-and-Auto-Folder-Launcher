# Bulk File & Folder Auto-Launcher (Python)

## Overview
A project i worked on during my internship at SSNIT HeadOffice.

This Python script automatically opens all files and subfolders inside:

* Desktop
* Documents
* Downloads

It uses multithreading to speed up execution and works across multiple operating systems.

## Features

* Recursive folder scanning
* Multi-threaded execution
* Cross-platform support (Windows / macOS / Linux)
* Safety confirmation before execution
* Error handling for inaccessible files

## Technologies Used

* Python
* os module
* platform module
* threading module
* subprocess module

## How It Works

The script:

1. Detects the user's home directory
2. Targets Desktop, Documents, and Downloads
3. Recursively scans subfolders
4. Opens each file/folder using OS-specific commands
5. Runs operations concurrently using threads

## Warning!!!

This script attempts to open *every file and folder* inside the selected directories. Use with caution.

