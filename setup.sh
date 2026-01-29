#!/usr/bin/env bash

cur_dir="$( cd "$(dirname "$0")" ; pwd -P )"
user="$(id -u -n)"

sudo apt update
sudo apt install -y libxml2-dev libxslt-dev python3-pip
sudo apt install -y python3-libcamera python3-kms++
sudo apt install -y python3-prctl libatlas-base-dev ffmpeg libopenjp2-7 python3-pip

sudo pip3 install -U pip --break-system-packages
sudo pip3 install -r ${cur_dir}/requirements.txt --break-system-packages
