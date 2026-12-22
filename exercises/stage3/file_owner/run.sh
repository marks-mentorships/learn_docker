# Exercise: Write files you own
#
# Most images run as root. On Linux and WSL, a file that root writes into a bind
# mount belongs to root, and you cannot edit it without sudo.
# Run the container with your own user and group number instead.
#
# 1. See your numbers:  id -u      and      id -g
# 2. Replace ____ with the flag that sets the user, in the form USER:GROUP.
#    Call id -u and id -g inside the command, so it works on every computer.
# 3. Run this file:  bash run.sh
# 4. Look at the owner:  ls -l out      Then press v.
#
# Run it again? First:  docker rm -f dlearn-writer
# "Permission denied" on WSL? Root owns the old file:  rm -f out/report.txt

mkdir -p out
docker run --name dlearn-writer ____ -v "$PWD/out:/out" alpine:3.25.1 \
  sh -c 'echo "written by user $(id -u)" > /out/report.txt'
