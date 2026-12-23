from pathlib import Path
from html import escape as esc
import pandas as pd
import streamlit as st
from dictionary_v3 import parse3
root=Path(__file__).resolve().parent
st.set_page_config(page_title='SteamPromise · Отзывы игроков',page_icon='🎮',layout='wide')
@st.cache_data
def load_data():
    return pd.read_csv(root/'result3/decisions.csv').fillna({'proof':''})
df=load_data()
st.html("""<style>
.stApp{background:#eff4f5;color:#152d40}
[data-testid="stHeader"]{background:transparent}
.stMainBlockContainer{max-width:1230px;padding:3.4rem 2rem 3rem}
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stVerticalBlock"][style*="border:"]{background:white;border-radius:18px!important}
[data-baseweb="tab-list"]{gap:26px}
[data-baseweb="tab"] p{font-weight:650;font-size:16px}
[data-baseweb="tab"][aria-selected="true"]{color:#007166}
[data-baseweb="tab-highlight"]{background:#007166}
[data-testid="stBaseButton-primary"]{background:#007568;border-color:#007568;border-radius:10px}
[data-testid="stBaseButton-primary"]:hover{background:#005249;border-color:#005249}
.sphead{background:#102a3e;color:white;display:flex;align-items:center;justify-content:space-between;border-radius:18px;overflow:hidden;position:relative;padding:28px 34px;min-height:148px}
.sphead svg{height:100%;position:absolute;right:0;top:0;width:48%}
.sphead>div{position:relative;z-index:1;max-width:70%}
.sphead strong{display:block;font-size:36px;letter-spacing:-1.5px;line-height:1.25;margin:4px 0}
.sphead small{color:#9debd4;font:600 12px monospace;letter-spacing:2px}
.sphead span{color:#dbe9ef;font-size:16px}
.sptitle{font-size:22px;font-weight:700;line-height:1.3;letter-spacing:-.5px;margin:0 0 4px}
.spinfo{color:#526978;font-size:14px;line-height:1.45}
.spline{padding:12px 0;border-top:1px solid #dae4e7}
.spflex{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.spflex b{font-size:18px}.sptag{font-size:13px;padding:4px 10px;border-radius:6px;font-weight:650;color:#46596d;background:#edf1f6}
.good{background:#d6f5ea;color:#006454}.bad{background:#ffebe2;color:#96351c}
.spbar{display:flex;height:9px;border-radius:5px;overflow:hidden;background:#dfe6eb;margin:10px 0}
.spquote{font-size:14px;background:#eef6f6;padding:12px 14px;border-left:3px solid #007568;margin-top:9px;overflow-wrap:anywhere}
.spline summary{color:#006e62;cursor:pointer;font-size:14px;font-weight:600;margin-top:6px}
.spline details{margin-top:6px}.spdecision{font-size:15px;margin-top:7px}
@media(max-width:700px){.stMainBlockContainer{padding:3.2rem 12px 1rem}.sphead{padding:20px;min-height:145px}.sphead svg{opacity:.5;width:60%}.sphead strong{font-size:28px}.sphead>div{max-width:100%}.sphead span{font-size:14px}[data-baseweb="tab"] p{font-size:14px}[data-baseweb="tab-list"]{gap:14px}}
</style>""")
page=(root/'Results.html').read_text(encoding='utf-8')
art=page.split('<div class="hero">',1)[1].split('<svg',1)[1].split('</svg>',1)[0]
st.html(f'<div class="sphead"><div><small>STEAMPROMISE　 /　 30 ИГР</small><strong>Отзывы игроков</strong><span>Сравните опыт игрока с обещаниями издателя в Steam.</span></div><svg{art}</svg></div>')
native,web=st.tabs(['Анализ на Python','HTML · сравнение и отчёт'])
labels={'+':('Похвала','good'),'−':('Критика','bad'),'?':('Без явной оценки',''),'+−':('Смешанная оценка','')}
actions={'Мало оценок':'Меньше пяти однозначных оценок. Пока рано делать выводы.','Поддержать примерами':'Игра обещает эту особенность, и похвалы больше. Покажите пример в трейлере.','Проверить скрытое преимущество':'Похвалы больше, а в описании тему не нашли. Проверьте, стоит ли рассказать о ней в рекламе.','Проверить обещание':'Критики больше, чем похвалы. Прочитайте жалобы и сверьте их с обещанием издателя.','Ручной разбор':'Прочитайте примеры отзывов, прежде чем менять описание.'}
def title(name,sub):
    st.html(f'<div class="sptitle">{esc(name)}</div><div class="spinfo">{esc(sub)}</div>')
def card(row,sign=None):
    label,color=labels[sign] if sign else (f'{row.n} из {row.N} отзывов','')
    pct=f'{100*row.n/row.N:.1f}'.replace('.',',')
    proof=f'<div class="spquote">…{esc(row.proof)}…</div>' if row.proof else ''
    claim='Есть в описании Steam' if row.b else 'В описании не нашли'
    bar=''.join(f'<i style="background:{col};width:{100*x/max(1,row.n)}%"></i>' for x,col in zip([row.pos,row.neg,row.mixed,row.unknown],['#007d70','#db6339','#ce9a26','#dfe6eb']))
    stats=f'<div class="spbar">{bar}</div><div class="spinfo">Похвала {row.pos}　·　Критика {row.neg}　·　Смешанные {row.mixed}　·　Без оценки {row.unknown}</div>'
    info=f'<div class="spinfo">Тему упомянули в {row.n} из {row.N} отзывов ({pct}%).</div>'
    return f'<div class="spline"><div class="spflex"><b>{esc(row.aspect)}</b><span class="sptag {color}">{label}</span></div>{info if sign else stats}<details><summary>{claim} · подробнее</summary>{proof}{stats if sign else info}<div class="spdecision">{esc(actions[row.action])}</div></details></div>'
with native:
    left,right=st.columns([1,1.1],gap='medium')
    with left,st.container(border=True):
        title('Ваш отзыв','Выберите игру и введите текст или оставьте пример.')
        games=sorted(df.game.unique())
        game=st.selectbox('Игра',games,index=next(i for i,x in enumerate(games) if x.startswith('UNCHARTED')))
        q=df[df.game==game]
        with st.form('input'):
            review=st.text_area('Текст отзыва','Сюжет отличный, но стрельба ужасная. Музыка шикарная!',height=135,max_chars=5000)
            st.form_submit_button('Разобрать отзыв  →',type='primary',width='stretch')
        st.caption('Ваш текст не попадает в исследование.')
    with right,st.container(border=True):
        found=parse3(review)
        title('Результат анализа','Оценка относится к вашему тексту. Числа ниже — к отзывам игроков.')
        if found:
            st.html(''.join(card(q[q.aspect==a].iloc[0],v) for a,v in found.items()))
        else:st.info('Введите отзыв с конкретной темой, например «Музыка отличная».')
        st.caption('Словарь может ошибаться в сложных фразах и при иронии.')
    with st.container(border=True):
        title('Что пишут другие игроки',f'{game} · {int(q.N.iloc[0])} отзывов. Одна строка — одна характеристика игры.')
        one,two=st.columns(2)
        filters=['Все темы','Есть в описании','Нет в описании','Похвалы больше','Критики больше','Меньше пяти оценок']
        f=one.selectbox('Показать',filters)
        sort=two.selectbox('Сначала', ['Чаще обсуждают','Больше похвалы','Больше критики'])
        masks=[q.n.ge(0),q.b.eq(1),q.b.eq(0),q.pos.gt(q.neg),q.neg.gt(q.pos),q.evaluated.lt(5)]
        table=q[masks[filters.index(f)]].sort_values(['n','pos','neg'][['Чаще обсуждают','Больше похвалы','Больше критики'].index(sort)],ascending=False)
        st.html('<div class="spinfo"><b style="color:#007d70">● Похвала</b>　<b style="color:#b64725">● Критика</b>　<b style="color:#946600">● Обе оценки</b>　● Без ясной оценки. Длина сегмента показывает долю среди упоминаний темы.</div>')
        if table.empty:st.info('Для этой игры нет тем с таким условием.')
        else:st.html(''.join(card(row) for _,row in table.iterrows()))
        with st.expander('Показать все числа в таблице'):
            view=table[['aspect','b','n','pos','neg','mixed','unknown','action']].copy()
            view['b']=view.b.map({0:'Нет',1:'Да'})
            view.columns=['Тема','В описании','Упоминания','Похвала','Критика','Смешанные','Без оценки','Рекомендация']
            st.dataframe(view,hide_index=True)
with web:
    st.iframe(page.replace("tab(location.hash?'study':'lab')","tab('compare')"),height=900,alt='SteamPromise — интерактивная HTML-версия')
    st.download_button('Скачать HTML для просмотра без интернета',page.encode('utf8'),'SteamPromise.html','text/html')
