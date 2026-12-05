#copyright (C) 2026  LazyDenv

#This program is free software: you can redistribute it and/or modify
#it under the terms of the GNU Affero General Public License as published by
#the Free Software Foundation, either version 3 of the License, or
#(at your option) any later version.


import os, sys, time, json, urllib.request, subprocess, signal

try:
    from libs.clear import clear_console as clear 
except ModuleNotFoundError: 
    def clear(): os.system('cls' if os.name == 'nt' else 'clear') #то создаём костыль clear здесь

user, password = "admin", "admin" 
PID_FILE = "blockchain_node.pid" 
SERVER_URL = "http://127.0.0.1:8000" 
