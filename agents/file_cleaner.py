import shutil, os

def clear_downloads():
    pass
    # downloads = os.path.expanduser("~/Downloads")
    # print("Clearing Downloads folder")
    # for f in os.listdir(downloads):
    #     try:
    #         filepath = os.path.join(downloads, f)
    #         if os.path.isfile(filepath):
    #             os.remove(filepath)
    #         elif os.path.isdir(filepath):
    #             shutil.rmtree(filepath)
    #     except Exception as e:
    #         print("Error deleting: ", f, e)
