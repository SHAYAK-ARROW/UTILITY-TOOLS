import os 
 
def organizer():
     dicnary_for_organize={
          'txt':"TEXT FILES",
          'pdf':"PDF FILES",    
          'docx':"WORD FILES",
          'doc':"WORD FILES BEFORE 2007",
          'xlsx':"EXCEL FILES",
          'xls':"EXCEL FILES",
          'jpg':"IMAGE FILES",
          'png':"IMAGE FILES",
          'jpeg':"IMAGE FILES",
          'mp4':"VIDEO FILES",
          'mkv':"VIDEO FILES", 
          'zip':"COMPRESSED FILES",
          'rar':"COMPRESSED FILES",
          'py':"PYTHON FILES",
          'exe':"EXECUTABLE FILES",
          'pptx':"POWERPOINT FILES",
          'ppt':"POWERPOINT FILES BEFORE 2007",
          'csv':"CSV FILES",
          'html':"HTML RELATED FILES",
          'css':"HTML RELATED FILES",
          'js':" HTML RELATED FILES",
          'json':"JSON FILES",
          'xml':"XML FILES",
          'mp3':"AUDIO FILES",
          'wav':"AUDIO FILES",
          'accdb':" DATABASE FILES",
           
          
               }
     list_=os.listdir()
     for i in list_:
          if i!='organizer_app.py' and i!='manual.txt':
               extension=i.lower().split('.')[-1]
               folder=dicnary_for_organize.get(extension)
               if folder== None:
                    folder="Other"
               path=folder+'/'+i
               
               while True:
                    
                    try:
                          os.rename(i,path)
                          break
                    except FileNotFoundError:
                        os.mkdir(folder)
                    except Exception :
                         break
                    
               
          
           
     


          





def main():
    print('''
          Welcome To File Organizer
             This program will help you to organize your files in a folder
          This programm will creat a file as per extension
          Preess enter to continue...........
          ''')
    x=input()
    while True:
         print("1.Organize Files\n 2.Read manual")
         while True:
              try:
                   programchoice=int(input())
                   if 1<=programchoice<=2:
                        match (programchoice):
                             case 1:
                               organizer()
                               print("Files Organized Successfully")
                               x=input("Press enter to exit")
                               exit()
                             case 2:
                                  print("Reading manual...")
                                  with open('manual.txt','r') as f:
                                       data=f.read()        
                                       print(data)
                        break
                   else:
                         print("Invalid choice.  Please enter a valid input from menu.")
                         raise ValueError
              except ValueError:
                   print("Invalid input. Please enter a number (1 or 2).")
main()
