

# __enter__
# __exit__


# with open('lesson3/data.txt') as f:
#     print(f.read())

from dataclasses import dataclass


# @dataclass
# class MyManager:
#     def __init__(self): # 1
#         print('Init method called')
    
#     def __enter__(self):
#         print('Enter method called') # 2
    
#     def __exit__(self,exc_type, exc_value, tb):
#         print('Exit method called') # 4
        

# with MyManager() as obj:
#     print('Body logic called') # 3


# @dataclass 
class FileManager:
    def __init__(self, mode, file_path, file):
        self.mode = mode, "r"
        self.file_path = file_path
        self.file =file, None
    
    
    def __enter__(self):
        self.file = open(self.file_path,self.mode)
        return self.file
    
    
    def __exit__(self,exc_type, exc_value, tb):
        if self.file:
            if not self.file.closed:
                self.file.close()
               
               
               
with FileManager('lesson3/data.txt','r') as file:
    print(file)
    # file.write('Tom\n')  
    # file.write('John')




#--------------STEP 2---------------------------------

# __enter__
# __exit__


# with open('lesson3/data.txt') as f:
#     print(f.read())

from dataclasses import dataclass


# @dataclass
# class MyManager:
#     def __init__(self): # 1
#         print('Init method called')
    
#     def __enter__(self):
#         print('Enter method called') # 2
    
#     def __exit__(self,exc_type, exc_value, tb):
#         print('Exit method called') # 4
        

# with MyManager() as obj:
#     print('Body logic called') # 3


# @dataclass 
# class FileManager:
#     file_path : str
#     mode : str = 'r'
#     file : str | None = None
    
    
#     def __enter__(self):
#         self.file = open(self.file_path,self.mode)
#         return self.file
    
    
#     def __exit__(self,exc_type, exc_value, tb):
#         if self.file:
#             if not self.file.closed:
#                 self.file.close()
               
               
               
# with FileManager('lesson3/data.txt','w') as file:
#     file.write('Tom\n')  
#     file.write('John')                 

# import psycopg2


# db_info = {
#     "database":"n70",
#     "user":"postgres",
#     "password":"123",
#     "host":"localhost",
#     "port":5432
# }


# class DatabaseManager:
#     def __init__(self,db_info):
#         self.conn = None
#         self.cur = None
        
#     def __enter__(self):
#         self.conn = psycopg2.connect(**db_info)
#         self.cur = self.conn.cursor()
#         return self.conn
        
        
    
#     def __exit__(self,exc_type, exc_value, tb):
#         if self.conn:
#             self.conn.commit()
#             self.cur.close()
#             self.conn.close()

# with DatabaseManager(db_info) as conn:
#     with conn.cursor() as cur:
#         select_person_query = '''select * from person;'''
#         cur.execute(select_person_query)
#         for person in cur.fetchall():
#             print(person)
            
            
            
    
        
# import psycopg2
# from contextlib import contextmanager

# @contextmanager
# def postgres_connection(db_info : dict):
#     conn = None
#     cur = None
#     try:
#         # Ulanish yaratish
#         conn = psycopg2.connect(**db_info)
#         cur = conn.cursor()
#         yield cur  
#         conn.commit()
#     except Exception as e:
#         if conn:
#             conn.rollback()
#             print("⚠️ Xato! Rollback bajarildi:", e)
#         raise
#     finally:
#         if cur:
#             cur.close()
#         if conn:
#             conn.close()


# with postgres_connection(db_info) as cur:
#     insert_data_query = '''insert into person(first_name,last_name,age,email)
#     values ('test','test',25,'test');'''
#     cur.execute(insert_data_query)




#--------------STEP 3 ---------------------------------


@dataclass
class Person:
    first_name : str
    last_name : str
    age : int
    email :  str | None = None
  
    def save(self):
        with psycopg2.connect(**db_info) as conn:
            with conn.cursor() as cur:
                insert_data_query = '''
                    insert into person(first_name,last_name,age,email) 
                    values (%s,%s,%s,%s);
                '''
                cur.execute(insert_data_query,(self.first_name,self.last_name,self.age,self.email))
                conn.commit()
                print('INSERT 0 1')
    
    @staticmethod
    def load():
        with psycopg2.connect(**db_info) as conn:
            with conn.cursor() as cur:
                person_list_query = '''select * from person;'''
                cur.execute(person_list_query)
                person_data = cur.fetchall()
                for person in person_data:
                    print(person)
