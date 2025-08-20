import os

current_path = os.getcwd()
print(f'My current working directory: {os.getcwd()}')

my_path = '/home'
os.chdir(my_path)

print(f'My current working directory: {os.getcwd()}')
os.chdir(current_path)
# print(os.listdir().where())



all_entries = os.listdir(current_path)
py_files = []
# print('All files: ', all_entries)
print('listing only .py files')
for entry in all_entries:
    full_path = os.path.join(current_path,entry)
    if os.path.isfile(full_path) and entry.endswith('.py'):
        py_files.append(entry)
        

print(py_files)



print(f'Current OS separater is: {os.sep}')

os.mkdir('NewDir')
print('Creating a new directory in current path: NewDir')

print("change name from NewDir to dir")
os.rename('NewDir','dir')
print(os.listdir())

print("removing the dir")
os.rmdir('dir')

# os.remove(os.path.join(current_path,'testfile.py'))

print(os.listdir())

print(f'Current User id: {os.getuid()}')
print(f'group id: {os.getgid()}')
print(f'process id: {os.getpid()}')

































