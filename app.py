import streamlit as st
import pandas as pd
#import plotly.figure_factory as ff  #시각화도구 plotly
#import plotly.express as px      #상호작용이 되는 그래프 생성
#import matplotlib.pyplot as plt  이것은 상호작용이 안 됨. 정적인 그래프

#global variable
url ="https://youtu.be/XyEOEBsa8I4"

#data app
df = pd.read_csv('./data/data.csv')

st.set_page_config(layout='wide', page_title='My App')

#html variable
html='''
<html>
    <head>
        <title>This is HTML APP</title>
    </head>
    <body>
        <h1> Informatics!!!</h1>
        <br>
        <hr>
        <h3> informatics</h3>
    </body>
</html>
'''

with open('./com_html.html','r',encoding='utf-8') as f:
        filehtml = f.read()
        f.close()

st.title('This is my first webapp!!')
col1, col2=st.columns((4,1))
with col1:
    with st.expander('Content1...'):
        st.subheader('Content1...')
        st.video(url)

    with st.expander('Content2_image...'):
        st.subheader('Content2_image...')
        st.image('./images/catdog.jpg')
        st.write('<h1>This is new title</h1>',unsafe_allow_html=True)  #html 코드를 직접 넣을 수 있음 /첫번째 방법
        st.markdown(html, unsafe_allow_html=True)   #html 소스를 저장하고 불러올 수 있음  /두번째 방법

    with st.expander('Content3_htmlContent...'):
        st.subheader('Content3_htmlContent...')
        import streamlit.components.v1 as htmlviewer
        htmlviewer.html(filehtml, height=800)

    with st.expander('Content4...'):
        st.subheader('Content4...')
        st.table(df)
        dff=df.groupby(by='name')[['kor','math','eng','info']].sum()
        st.table(dff)

        melted = df.melt(id_vars='name', value_vars=['kor','math','eng','info'], var_name='subject', value_name='score')
        #fig=px.bar(melted, x='name', y='score', color='subject', barmode='group', title='학생별 과목 점수')
        #st.plotly_chart(fig)
        
        
        #st.plotly_chart(df)

        #st.plotly_chart(dff)

with col2:
    with st.expander('Tips...'):
        st.subheader('Tips...')
        