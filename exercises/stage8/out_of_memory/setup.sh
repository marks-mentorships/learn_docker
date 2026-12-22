# Runs a job that needs more memory than it may use. Given: do not edit.
docker rm -f dlearn-bigjob >/dev/null 2>&1
docker run -d --name dlearn-bigjob --memory 64m --memory-swap 64m python:3.13.18-slim-bookworm python -u -c '
print("reading file")
data = []
while len(data) < 40:
    data.append(b"x" * 10_000_000)
print("done")
' >/dev/null
docker wait dlearn-bigjob >/dev/null
echo "The job has ended. Look: docker ps -a --filter name=dlearn-bigjob"
