FROM public.ecr.aws/d3j8x8q7/olympus-base:latest
WORKDIR /app
COPY challenge.py test_challenge.py ./
CMD ["python", "test_challenge.py"]
