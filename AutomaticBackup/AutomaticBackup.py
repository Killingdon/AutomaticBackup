from datetime import date
from shutil import copyfile

date_backup = date.today();
print(date_backup)

str_date_backup = str(date_backup.replace('-','.'))
print(str_date_backup)

path_input = r'C:\Users\User\Documents\SQL Server Management Studio\Shop\Shop\dbo.Table.sql'
path_output = r'C:\Users\User\Desktop\books' + '\\' + str_date_backup + ' - Master Backup.xlsx'

print(path_output)

copyfile(path_input,path_output)