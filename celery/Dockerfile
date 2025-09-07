# Use the same Python base image for consistency
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /celery

# Copy the current directory contents into the container at /celery
COPY . /celery

# Install dependencies
RUN pip install celery

# Start the Celery worker
CMD ["celery", "-A", "tasks", "worker", "--loglevel=info", "--autoscale=10,3"]
