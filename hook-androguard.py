from PyInstaller.utils.hooks import collect_data_files, collect_submodules, copy_metadata

# Collect data files
datas = collect_data_files('androguard')

# Collect submodules
hiddenimports = collect_submodules('androguard')

# Copy metadata
datas += copy_metadata('androguard')
