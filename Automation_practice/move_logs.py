import os;
import shutil; # high-level file operations like moving files

source_dir = 'logs';
destination_dir = 'archive';

current_dir= os.path.dirname(os.path.abspath(__file__));
source_path= os.path.join(current_dir, source_dir);
destination_path= os.path.join(current_dir,destination_dir);

if not os.path.exists(source_path):
    print(f"Error Source directory '{source_dir}' does not exist.");
    exit();
if not os.path.exists(destination_path):
    print(f"Error Destination directory '{destination_dir}' does not exist.");
    exit();

for files in os.listdir(source_path):
    if files.endswith('.log'):
        source_file=os.path.join(source_path,files);
        destination_file= os.path.join(destination_path,files);

    try:
        shutil.move(source_file,destination_file);
        print(f"File Moved from '{source_file}' to '{destination_file}'");
    except Exception as e:
        print(f"Error in moving the file");

print("Migrated files successfully");

