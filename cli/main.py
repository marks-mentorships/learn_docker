"""docker-learn: Learn Docker."""

from pathlib import Path

import typer
from learn_engine import Course, Hooks, run

from verifier.docker import DockerVerifier, remove_course_images, remove_course_objects

ROOT = Path(__file__).resolve().parent.parent


def clean_docker(course: Course, yes: bool) -> None:
    remove_course_objects()
    remove_course_images()


app = run(
    ROOT,
    name="docker-learn",
    verifiers={"docker": DockerVerifier},
    hooks=Hooks(reset_steps=[clean_docker]),
    reset_warning="It also removes the containers, networks, volumes and images whose names start with dlearn-.",
)


@app.command()
def cleanup() -> None:
    """Remove every container, network, volume and image this course made. Progress stays."""
    remove_course_objects()
    remove_course_images()
    typer.echo("Removed everything named dlearn-. The four base images are still here.")


if __name__ == "__main__":
    app()
