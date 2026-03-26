# Anime Recommendation Generator

This project reads a list of anime titles from a text file and generates short personalized anime recommendations using the OpenAI API. The final recommendations are saved into a CSV file for easy analysis and reuse.

## Overview

The script performs a simple ETL-style workflow:

- **Extract**: reads anime titles from a `.txt` file
- **Transform**: sends each title to the OpenAI API to generate a short recommendation with two related anime titles
- **Load**: saves the results into a `.csv` file

This project is useful as a beginner-friendly example of how to combine Python, file handling, APIs, and pandas into a small recommendation pipeline.

