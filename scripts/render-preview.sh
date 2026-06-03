#!/usr/bin/env bash

python3 -m manim --renderer=opengl -qh -p $(dirname $0)/../src/main.py "$@"