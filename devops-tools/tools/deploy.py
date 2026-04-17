import os
import sys


def main():

    image = sys.argv[1] if len(sys.argv) > 1 else "nginx"
    print(f"Deploying {image} container ...")

# container run
    os.system(f"docker run -d -p 8080:80 {image}")
    print("container ishga tushdi! ")
