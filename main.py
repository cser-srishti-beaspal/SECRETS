import os

def main():
    # Retrieve the secret from the environment variables
    secret_token = os.environ.get("MY_SECRET_TOKEN")
    
    if not secret_token:
        print("❌ Error: MY_SECRET_TOKEN environment variable is not set.")
        print("Please configure the secret in GitHub repository settings and ensure it is passed to the workflow.")
        return
        
    print("✅ Successfully retrieved the secret token from the environment!")
    print(f"Token character count: {len(secret_token)}")
    
    # Printing the token directly will show GitHub's automatic log masking feature.
    # GitHub Actions scans the console output and replaces any secret values with "***".
    print(f"Direct print (should be masked by GitHub Actions): {secret_token}")

if __name__ == "__main__":
    main()
