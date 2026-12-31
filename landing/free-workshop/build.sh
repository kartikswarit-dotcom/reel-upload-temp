#!/bin/sh
# usage: build.sh <commit-sha-holding-images> [form.html]
python3 build.py "https://raw.githubusercontent.com/kartikswarit-dotcom/reel-upload-temp/$1/landing/free-workshop/" https://masood.flexifunnels.com/free-workshop-thank-you https://masood.flexifunnels.com/free-workshop- $2
