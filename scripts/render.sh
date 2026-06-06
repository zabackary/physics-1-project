#!/usr/bin/env bash

python3 -m manim --renderer=opengl --write_to_movie -qh $(dirname $0)/../src/main.py "$@"