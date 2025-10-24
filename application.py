import streamlit as st
import sqlite3 as sq
import pandas as pd
conn=sq.connect('student.db')
cursor=conn.cursor()
st.markdown(
    """
<style>
.stApp{
background-color:blue;
background-size:cover;
}
.stSidebar{
background-color:yellow;
}
}
</style>

""",
unsafe_allow_html=True
    )







def create_table():
    table="""
create table stu(
id text primary key,
name text not null,
phno integer unique not null check (length(phno)=10),
address text not null,
gender text not null,
age integer not null,
course text not null
)
"""
    cursor.execute(table)




#========================================

def add_student():
    name=st.text_input('enter your name here:')
    phno =st.number_input('enter your mobile number:',min_value=0)
    address=st.text_input('enter your address')
    gender=st.radio('gender',['male','female'])
    age=st.number_input('enter your age',min_value=19,max_value=30)
    course=st.text_input('enter the course')
    query="select count(rowid) from stu"
    cursor.execute(query)
    res=cursor.fetchall()[0][0]
    ids='QSP'+name[:3]+str(res+1)
    create=st.button('submit',type='primary')
    if create:
            q="insert into stu values(?,?,?,?,?,?,?)"
            cursor.execute(q,(ids,name,phno,address,gender,age,course))
            conn.commit()
            st.success('data added sucessfully...')
            st.balloons()
    
    
    
#===============================
def display():
    query ="select * from stu"
    cursor.execute(query)
    res=cursor.fetchall()
    r=pd.DataFrame(res,columns=['id','name','phno','address','gender','age',
                                'course'])
    st.table(r)
#=======================
def remove_student():
    phno=st.number_input('enter the phno:',min_value=0)
    delete=st.button('DELETE',type='primary')
    if delete :
        query="delete from stu where phno =?"
        cursor.execute(query,(phno,))
        conn.commit()
        st.success('data removed successfully')

#==============================
def update_student():
    phno=st.number_input('enter the phno:',min_value=0)
    course=st.text_input('enter the course:')
    update=st.button('UPDATE',type='primary')
    if update:
        query="update stu set course=? where phno=?"
        cursor.execute(query,(course,phno))
        conn.commit()
        st.success('data updated successfully')
#=============================================

def logout():
    st.session_state.is_logged=False
    st.warning('logout completed')
    st.rerun()


st.title('student management system')

if 'is_logged' not in st.session_state:
    st.session_state.is_logged=False
#create_table()
if not st.session_state.is_logged:
    u_n=st.text_input('enter user_name')
    password=st.text_input('enter password',type='password')
    login=st.button('login')
    if login:
        if u_n =='Admin' and password=='Admin@123':
            st.session_state.is_logged=True
            st.rerun()
elif st.session_state.is_logged:
            operations=['add the student','remove the student','update the student',
                'display the student','logout']
            option=st.sidebar.selectbox('menu',operations)
            if option=='add the student':
                add_student()
            elif option== 'display the student':
                display()
            elif option=='remove the student':
                remove_student()
            elif option=='update the student':
                update_student()
            elif option=='logout':
                logout()




       







#background-image:url("https://plus.unsplash.com/premium_photo-1664474619075-644dd191935f?ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&q=80&w=869");


