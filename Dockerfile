
# Use python 3.11 base image -> an OS where a version of python is already running.
FROM python:3.11-slim

# Set working directory -> we call it `app` here.
WORKDIR /app

# Copy requirements and install dependencies.
# We copy all the requirements to the working directory and then install them one by one. 
COPY requirements.txt .   
RUN pip install --no-cache-dir -r requirements.txt


# Copy the rest of application code
COPY . .


# Expose the application port
EXPOSE 8000

# Write the command to run your FastAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]


