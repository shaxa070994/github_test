

# 1) @commit => nomli decorator yaratasiz ( decorator vazifasi conn.commit() qilish)
# 2)@permission_required() nomli decorator yaratasiz 
# ( vazifasi agar user ni role admin bolsa posting create , delete qila oladi , aks holda yo'q)



import psycopg2
from functools import wraps

conn = psycopg2.connect(
    database="n70",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)

def commit(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        cur = conn.cursor()
        try:
            result = func(cur, *args, **kwargs)
            conn.commit()
            print('Malumotlar saqlandi')
            return result
        except Exception as e:
            conn.rollback()
            print('tranzaksiya bekor qilindi')
        finally:
            cur.close()
    return wrapper



@commit
def create_post(cur, title, content):
    cur.execute("INSERT INTO post (title, content) VALUES (%s, %s)", (title, content))

create_post('commit dekoratori yozildi')




#-------------------------permission_required---------------------------------------------------------

def permission_required(kerakli_rol):
    def dekorator(funksiya):
        def ichki_funks(user_rol, *args, **kwargs):
            if user_rol == kerakli_rol:
                print(f'Ruxsat berildi ({user_rol})')
                return funksiya(user_rol, *args, **kwargs)
            else:
                print(f'Sizda bu amalni bajarishga ruxsat yoq'
                      f'Faqat '{kerakli_rol}' foydalanuvchi bajarishi mumkin')
        return ichki_funks
    return dekorator



@permission_required("admin")
def post_ochirish(user_rol, post_id):
    print(f'Post {post_id} ochirildi')

@permission_required("admin")
def post_yaratish(user_rol, sarlavha):
    print(f'Yangi post yaratildi: {sarlavha}')



post_yaratish('admin', 'Hayot darsi')
post_ochirish('admin', 15)

post_yaratish('user', 'foydalanuvchi posti')
post_ochirish('shoptoli', 22)
