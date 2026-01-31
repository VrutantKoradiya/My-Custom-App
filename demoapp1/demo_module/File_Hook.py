# demoapp1/demo_module/File_Hook.py
import frappe

def before_write_file(filedata=None, **kwargs):
    """
    Runs before file is written to disk or custom location.
    Frappe passes 'file_size' and maybe other kwargs.
    """
    print("----------------------------------------")
    print("📂 BEFORE WRITE FILE HOOK TRIGGERED")
    if filedata:
        print("File name:", filedata.get("file_name"))
    print("File size:", kwargs.get("file_size"))
    print("----------------------------------------")


def write_file(filedata, **kwargs):
    """
    Custom implementation for writing files (can be local, S3, CDN etc.)
    """
    print("----------------------------------------")
    print("✏️ CUSTOM WRITE FILE HOOK TRIGGERED")
    print("File name:", filedata.get("file_name"))
    print("Now uploading to custom storage (example)...")
    print("----------------------------------------")
    # Implement your actual storage logic here (e.g., save to folder or S3)
    # IMPORTANT: return dict with 'file_name' and 'file_url' if you want Frappe File doctype to work
    return {
        "file_name": filedata.get("file_name"),
        "file_url": f"/files/{filedata.get('file_name')}",  # example path
    }


def delete_file(filedata, **kwargs):
    """
    Custom implementation for deleting files
    """
    print("----------------------------------------")
    print("🗑️ DELETE FILE HOOK TRIGGERED")
    print("File name:", filedata.get("file_name"))
    print("Only thumbnail:", kwargs.get("only_thumbnail"))
    print("Deleting from custom storage (example)...")
    print("----------------------------------------")
    # Implement your deletion logic here

