from tkinter import *
from tkinter import ttk
from tkinter import font
from tkinter import scrolledtext
from tkinter import messagebox
from requests import get
from requests import exceptions
import webbrowser
import re
from pathlib import Path


# функция вывода changelog при нажатии на версию
def changelog(*args):
    messagebox.showinfo('История изменении', 'v0.1 (20200620):'
                                             '\n- первая версия;'
                                             '\n'
                                             '\nv0.2 (20200627):'
                                             '\n- оптимизировал код;'
                                             '\n- сделал проверку правильность ссылки'
                                             '\n- исправил ошибку, если пользователь не указывал избранные'
                                             '\n- мелкие изменения')


# функция для вывода сообщении о проблеме ссылки
def msg_err_url():
    messagebox.showinfo('Ошибка', 'Вероятные проблемы:'
                                  '\n- Не указали ссылку;'
                                  '\n- В указанной ссылке нет плейлиста;'
                                  '\n- В указанной ссылке плейлист не от Iedem;'
                                  '\n- Нет соединения с интернетом.')


# функция для формирования списка всех каналов
def dwnld_all_channel():
    # качаем ссылку, если проблемы со ссылкой, то выводим ошибку
    url = mp3u_entry.get()
    try:
        playlist = get(url)
    except exceptions.MissingSchema:
        msg_err_url()

    playlist_list = []
    json_list = []

    # переводим в utf8 и добавляем каждую строку в список
    playlist.encoding = 'utf-8'
    for playlist_line in playlist.text.split('\n'):
        playlist_list.append(playlist_line.strip('\r'))

    # находим строку с названием канала и добавлем ее в список
    for playlist_line_2 in playlist_list:
        if '#EXTINF' in playlist_line_2:
            json_list.append(playlist_line_2.split(',')[1].strip())

    # сортируем каналы и выводим их
    n = 1
    for k in sorted(json_list):
        all_channels.insert('end', f'{n}.\t{k}\n')
        n += 1
   
   # читаем файл моих каналов
    fav_path = Path(__file__).parent / 'favorits.txt'
    with open(fav_path, 'r', encoding='utf-8') as fl:
      my_channel_list=fl.read().splitlines()
      fl.close() 
   
    for c in my_channel_list:
        favorites_channels.insert('end', f'{c.upper()}\n')


# функция, которая конвентирует и сортирует
def convert_playlist():
    # качаем ссылку, если проблемы со ссылкой, то выводим ошибку
    url = mp3u_entry.get()
    try:
        playlist = get(url)
    except exceptions.MissingSchema:
        msg_err_url()

    json_list = []
    playlist_list = []
    temp_dict = {}
    group_edited_list = []
    num_on_list = []
    group_del_list = []
    temp_num = 0
    duplicate_list = []

    # переводим в utf8 и добавляем каждую строку в список
    playlist.encoding = 'utf-8'
    for playlist_line in playlist.text.split('\n'):
        playlist_list.append(playlist_line.strip('\r'))

    # каждый необходимый "тег" добавляем в словарь
    for playlist_line_2 in playlist_list:
        if '#EXTINF' in playlist_line_2:
            temp_dict['tvg-rec'] = playlist_line_2.split(',')[0][10:]
            # если в #EXTINF есть атрибут tvg-name="...", берем имя канала из него,
            # иначе - из текста после запятой
            tvg_name_match = re.search(r'tvg-name="([^"]*)"', playlist_line_2)
            if tvg_name_match:
                temp_dict['tvg-name'] = tvg_name_match.group(1).strip()
            else:
                temp_dict['tvg-name'] = playlist_line_2.split(',')[1].strip()
            temp_dict['tvg-logo'] = 'https://tv.sdckz.com/logo/' + temp_dict['tvg-name'].replace(' ', '') + '.png'
        elif '#EXTGRP' in playlist_line_2:
            temp_dict['group-title'] = playlist_line_2.replace('#EXTGRP:', '').strip()
        elif playlist_line_2.strip().startswith('http'):
            # ссылка может содержать http в атрибутах (например #EXTM3U url-tvg="http://..."),
            # поэтому проверяем, что строка начинается именно с ссылки
            temp_dict['link'] = playlist_line_2.strip()
            # запись считаем каналом только если у неё уже есть имя (защита от неполных данных)
            if 'tvg-name' in temp_dict:
                json_list.append(temp_dict)
            temp_dict = {}

    # получаем статус checkbutton всех групп
    if group_del_state_1.get():
        group_del_list.append('Новый сайт - edemtv.me')
    if group_del_state_2.get():
        group_del_list.append('новости')
    if group_del_state_3.get():
        group_del_list.append('кино')
    if group_del_state_4.get():
        group_del_list.append('музыка')
    if group_del_state_5.get():
        group_del_list.append('познавательные')
    if group_del_state_6.get():
        group_del_list.append('детские')
    if group_del_state_7.get():
        group_del_list.append('развлекательные')
    if group_del_state_8.get():
        group_del_list.append('другие')
    if group_del_state_9.get():
        group_del_list.append('спорт')
    if group_del_state_10.get():
        group_del_list.append('HD')
    if group_del_state_11.get():
        group_del_list.append('взрослые')
    if group_del_state_12.get():
        group_del_list.append('Հայկական')
    if group_del_state_13.get():
        group_del_list.append('українські')
    if group_del_state_14.get():
        group_del_list.append('USA')
    if group_del_state_15.get():
        group_del_list.append('беларускія')
    if group_del_state_16.get():
        group_del_list.append('azərbaycan')
    if group_del_state_17.get():
        group_del_list.append('ქართული')
    if group_del_state_18.get():
        group_del_list.append('қазақстан')
    if group_del_state_19.get():
        group_del_list.append('точик')
    if group_del_state_20.get():
        group_del_list.append('o\'zbek')
    if group_del_state_21.get():
        group_del_list.append('moldovenească')
    if group_del_state_22.get():
        group_del_list.append('türk')
    if group_del_state_23.get():
        group_del_list.append('ישראלי')
    if group_del_state_24.get():
        group_del_list.append('HD Orig')
    if group_del_state_25.get():
        group_del_list.append('4K')

    # получаем список избранных каналов (в верхнем регистре, чтобы сопоставление не зависело от регистра)
    favorites_list = favorites_channels.get('1.0', END)
    favorites_list = [fav.strip().upper() for fav in favorites_list.split('\n') if fav.strip()]

    # из вышесозданного словаря формируем новый плейлист. Также производится удаление выбранных групп (по checkbutton)
    for playlist_line_3 in json_list:
        if playlist_line_3['tvg-name'].upper() in favorites_list and playlist_line_3['tvg-name'].upper() not in duplicate_list:
            if playlist_line_3['group-title'] not in group_del_list:
                group_edited_list.append(f'''#EXTINF:0 group-title="{playlist_line_3['group-title']}"\
 tvg-name="{playlist_line_3['tvg-name']}" tvg-logo="{playlist_line_3['tvg-logo']}"\
 {playlist_line_3['tvg-rec']},{playlist_line_3['tvg-name']}''')
                group_edited_list.append(playlist_line_3['link'])
                duplicate_list.append(playlist_line_3['tvg-name'].upper())


    # формируем список избранных с получением их номера строк из вышесозданного плейлиста
    while temp_num < len(favorites_list):
        for num, val in enumerate(group_edited_list):
            # канал ищем только в строках #EXTINF (по ссылке совпадение ложное)
            if val.startswith('#EXTINF') and favorites_list[temp_num] in val.upper():
                # добавляем номер строки канала и номер следующей за ней ссылки
                if num + 1 < len(group_edited_list):
                    num_on_list.append(num)
                    num_on_list.append(num + 1)
        temp_num += 1

    # создаем плейлист с избранными каналами или просто шапку, если пользователь не пожелал избранных
    pre_finish_fav_list = ['#EXTM3U x-tvg-url="http://epg.it999.ru/epg.xml.gz"']
    if favorites_list:
        for k in num_on_list:
            pre_finish_fav_list.append(group_edited_list[k])

    # удаляем из созданного плейлиста избранные каналы (чтобы не было дублей), и соединяем его к избранному плейлисту
    if favorites_list:
        for i in sorted(set(num_on_list), reverse=True):
            # защита от выхода за границы списка (дублирующиеся номера индексов)
            if 0 <= i < len(group_edited_list):
                del group_edited_list[i]
    # del group_edited_list[0]
    finish_fav_list_both = pre_finish_fav_list + group_edited_list

    # создаем конечный плейлист в файл (рядом со скриптом, вне зависимости от рабочей директории)
    out_path = Path(__file__).parent / 'pl.m3u8'
    with open(out_path, 'w', encoding='utf-8') as fin_file:
        for j in finish_fav_list_both:
            fin_file.write(j + '\n')

    # сообщаем пользователю, куда сохранен файл
    messagebox.showinfo('Готово', f'Плейлист сохранен в файл:\n{out_path}\n'
                                  f'Каналов в плейлисте: {len(finish_fav_list_both) - 1}')


# создаем интерфейс с названием и указываем, чтобы размер окна был фиксированным
root = Tk()
root.title('IEDEM Converter')
root.resizable(width=False, height=False)

# создаем разметки и шрифт
mainframe = ttk.Frame(root, borderwidth=5, width=200, height=100)
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
font_bold = font.Font(weight='bold', size=10)

# далее идут виджеты
ttk.Label(mainframe, text='Введите ссылку на плейлист:', font=font_bold)\
    .grid(column=0, row=0, sticky=W, columnspan=2)

mp3u_entry = ttk.Entry(mainframe, width=98)
mp3u_entry.grid(column=0, row=1, sticky=W, columnspan=6)
mp3u_entry.focus()


# функция вставки из буфера обмена (Ctrl+V, Shift+Insert, клик правой кнопкой)
def paste_from_clipboard(event=None):
    try:
        clipboard_text = root.clipboard_get()
    except TclError:
        # в буфере обмена ничего нет
        return
    # удаляем пробелы и переносы строк, чтобы вставить корректную ссылку
    mp3u_entry.delete(0, END)
    mp3u_entry.insert(0, clipboard_text.strip())
    return 'break'


mp3u_entry.bind('<Control-v>', paste_from_clipboard)
mp3u_entry.bind('<<Paste>>', paste_from_clipboard)
mp3u_entry.bind('<Shift-Insert>', paste_from_clipboard)

# контекстное меню поля ввода (правая кнопка мыши)
entry_menu = Menu(root, tearoff=0)
entry_menu.add_command(label='Вставить', command=paste_from_clipboard)
entry_menu.add_command(label='Очистить', command=lambda: mp3u_entry.delete(0, END))


def show_entry_menu(event):
    entry_menu.tk_popup(event.x_root, event.y_root)


mp3u_entry.bind('<Button-3>', show_entry_menu)

ttk.Label(mainframe, text='Выберите группы, которые необходимо исключить:', font=font_bold)\
    .grid(column=0, row=2, sticky=W, columnspan=6)

group_del_state_1 = BooleanVar()
group_del_state_1.set(True)
group_del_1 = ttk.Checkbutton(mainframe, text='Новый сайт - edemtv.me', var=group_del_state_1)\
    .grid(column=0, row=3, sticky=W)

group_del_state_2 = BooleanVar()
group_del_state_2.set(False)
group_del_2 = ttk.Checkbutton(mainframe, text='новости', var=group_del_state_2)\
    .grid(column=0, row=4, sticky=W)

group_del_state_3 = BooleanVar()
group_del_state_3.set(False)
group_del_3 = ttk.Checkbutton(mainframe, text='кино', var=group_del_state_3)\
    .grid(column=0, row=5, sticky=W)

group_del_state_4 = BooleanVar()
group_del_state_4.set(False)
group_del_4 = ttk.Checkbutton(mainframe, text='музыка', var=group_del_state_4)\
    .grid(column=0, row=6, sticky=W)

group_del_state_5 = BooleanVar()
group_del_state_5.set(False)
group_del_5 = ttk.Checkbutton(mainframe, text='познавательные', var=group_del_state_5)\
    .grid(column=0, row=7, sticky=W)

group_del_state_6 = BooleanVar()
group_del_state_6.set(False)
group_del_6 = ttk.Checkbutton(mainframe, text='детские', var=group_del_state_6)\
    .grid(column=0, row=8, sticky=W)

group_del_state_7 = BooleanVar()
group_del_state_7.set(False)
group_del_7 = ttk.Checkbutton(mainframe, text='развлекательные', var=group_del_state_7)\
    .grid(column=0, row=9, sticky=W)

group_del_state_8 = BooleanVar()
group_del_state_8.set(False)
group_del_8 = ttk.Checkbutton(mainframe, text='другие', var=group_del_state_8)\
    .grid(column=1, row=3, sticky=W)

group_del_state_9 = BooleanVar()
group_del_state_9.set(False)
group_del_9 = ttk.Checkbutton(mainframe, text='спорт', var=group_del_state_9)\
    .grid(column=1, row=4, sticky=W)

group_del_state_10 = BooleanVar()
group_del_state_10.set(False)
group_del_10 = ttk.Checkbutton(mainframe, text='HD', var=group_del_state_10)\
    .grid(column=1, row=5, sticky=W)

group_del_state_11 = BooleanVar()
group_del_state_11.set(False)
group_del_11 = ttk.Checkbutton(mainframe, text='взрослые', var=group_del_state_11)\
    .grid(column=1, row=6, sticky=W)

group_del_state_12 = BooleanVar()
group_del_state_12.set(False)
group_del_12 = ttk.Checkbutton(mainframe, text='Հայկական', var=group_del_state_12)\
    .grid(column=1, row=7, sticky=W)

group_del_state_13 = BooleanVar()
group_del_state_13.set(False)
group_del_13 = ttk.Checkbutton(mainframe, text='українські', var=group_del_state_13)\
    .grid(column=1, row=8, sticky=W)

group_del_state_14 = BooleanVar()
group_del_state_14.set(False)
group_del_14 = ttk.Checkbutton(mainframe, text='USA', var=group_del_state_14)\
    .grid(column=1, row=9, sticky=W)

group_del_state_15 = BooleanVar()
group_del_state_15.set(False)
group_del_15 = ttk.Checkbutton(mainframe, text='беларускія', var=group_del_state_15)\
    .grid(column=3, row=3, sticky=W)

group_del_state_16 = BooleanVar()
group_del_state_16.set(False)
group_del_16 = ttk.Checkbutton(mainframe, text='azərbaycan', var=group_del_state_16)\
    .grid(column=3, row=4, sticky=W)

group_del_state_17 = BooleanVar()
group_del_state_17.set(False)
group_del_17 = ttk.Checkbutton(mainframe, text='ქართული', var=group_del_state_17)\
    .grid(column=3, row=5, sticky=W)

group_del_state_18 = BooleanVar()
group_del_state_18.set(False)
group_del_18 = ttk.Checkbutton(mainframe, text='қазақстан', var=group_del_state_18)\
    .grid(column=3, row=6, sticky=W)

group_del_state_19 = BooleanVar()
group_del_state_19.set(False)
group_del_19 = ttk.Checkbutton(mainframe, text='точик', var=group_del_state_19)\
    .grid(column=3, row=7, sticky=W)

group_del_state_20 = BooleanVar()
group_del_state_20.set(False)
group_del_20 = ttk.Checkbutton(mainframe, text='o\'zbek', var=group_del_state_20)\
    .grid(column=3, row=8, sticky=W)

group_del_state_21 = BooleanVar()
group_del_state_21.set(False)
group_del_21 = ttk.Checkbutton(mainframe, text='moldovenească', var=group_del_state_21)\
    .grid(column=3, row=9, sticky=W)

group_del_state_22 = BooleanVar()
group_del_state_22.set(False)
group_del_22 = ttk.Checkbutton(mainframe, text='türk', var=group_del_state_22)\
    .grid(column=4, row=3, sticky=W)

group_del_state_23 = BooleanVar()
group_del_state_23.set(False)
group_del_23 = ttk.Checkbutton(mainframe, text='ישראלי', var=group_del_state_23)\
    .grid(column=4, row=4, sticky=W)

group_del_state_24 = BooleanVar()
group_del_state_24.set(False)
group_del_24 = ttk.Checkbutton(mainframe, text='HD Orig', var=group_del_state_24)\
    .grid(column=4, row=5, sticky=W)

group_del_state_25 = BooleanVar()
group_del_state_25.set(False)
group_del_25 = ttk.Checkbutton(mainframe, text='4K', var=group_del_state_25)\
    .grid(column=4, row=6, sticky=W)

ttk.Label(mainframe, text='Все каналы:', font=font_bold)\
    .grid(column=0, row=10, sticky=W)
ttk.Label(mainframe, text='Избранные каналы:', font=font_bold)\
    .grid(column=3, row=10, sticky=W)

all_channels = scrolledtext.ScrolledText(mainframe, width=33, height=15)
all_channels.grid(column=0, row=11, columnspan=3)

favorites_channels = scrolledtext.ScrolledText(mainframe, width=33, height=15)
favorites_channels.grid(column=3, row=11, columnspan=3)


# функция сохранения списка избранных каналов в favorits.txt
def save_favorites():
    # обновляем интерфейс перед чтением содержимого (иначе get() может вернуть устаревшие данные)
    favorites_channels.update()
    # берем строки из правого столбца, отбрасываем пустые и дубликаты
    lines = favorites_channels.get('1.0', END).split('\n')
    result = []
    seen = set()
    for line in lines:
        name = line.strip()
        if name and name.upper() not in seen:
            result.append(name)
            seen.add(name.upper())

    # сохраняем файл рядом со скриптом
    fav_path = Path(__file__).parent / 'favorits.txt'
    with open(fav_path, 'w', encoding='utf-8') as fav_file:
        fav_file.write('\n'.join(result) + '\n')

    return result


# функция переноса выбранного канала из левого столбца в правый (двойной клик)
def add_channel_to_favorites(event=None):
    # обновляем интерфейс перед чтением (иначе index() по координатам может вернуть устаревшие данные)
    all_channels.update()
    # определяем строку под курсором по координатам клика
    try:
        line_number = int(all_channels.index(f'@{event.x},{event.y}').split('.')[0])
    except TclError:
        return
    line_text = all_channels.get(f'{line_number}.0', f'{line_number}.0 lineend')
    # отбрасываем номер вида "12.\t"
    channel_name = line_text.split('\t', 1)[-1].strip()
    if not channel_name:
        return

    # добавляем в правый столбец, если еще нет (сверяемся с favorits.txt как с источником истины)
    fav_path_check = Path(__file__).parent / 'favorits.txt'
    existing = set()
    if fav_path_check.exists():
        existing = {l.strip().upper() for l in fav_path_check.read_text(encoding='utf-8').splitlines()}
    if channel_name.upper() not in existing:
        favorites_channels.insert(END, channel_name + '\n')

    # сразу сохраняем favorits.txt
    save_favorites()


# номер строки в правом столбце, на которой был правый клик
fav_menu_line = None


# функция удаления выбранной записи из правого столбца (правый клик), с сохранением файла
def remove_channel_from_favorites():
    if fav_menu_line is None:
        return
    favorites_channels.delete(f'{fav_menu_line}.0', f'{fav_menu_line}.0 lineend +1line')
    save_favorites()


# двойной клик по каналу слева - перенос в избранное с сохранением favorits.txt
all_channels.bind('<Double-Button-1>', add_channel_to_favorites)

# контекстное меню правого столбца: удалить запись (с сохранением favorits.txt)
fav_menu = Menu(root, tearoff=0)
fav_menu.add_command(label='Удалить запись', command=remove_channel_from_favorites)


def show_fav_menu(event):
    global fav_menu_line
    # запоминаем строку под курсором в момент правого клика
    fav_menu_line = int(favorites_channels.index(f'@{event.x},{event.y}').split('.')[0])
    fav_menu.tk_popup(event.x_root, event.y_root)


favorites_channels.bind('<Button-3>', show_fav_menu)

# виджет, который при нажатии запускает функцию создания списка всех каналов
ttk.Button(mainframe, text="Загрузить", command=dwnld_all_channel)\
    .grid(column=1, row=10, sticky=W)

# виджет, который при нажатии запускает функцию конвентирования
ttk.Button(mainframe, text='КОНВЕРТИРОВАТЬ!', command=convert_playlist)\
    .grid(column=0, row=12, sticky=(W, E), columnspan=6)

author = ttk.Label(mainframe, text='daradan')
author.grid(column=5, row=13, sticky=E)
author.bind('<Button-1>', lambda event: webbrowser.open("https://github.com/daradan?tab=repositories"))

donate = ttk.Label(mainframe, text='donate')
donate.grid(column=0, row=13, sticky=W)
donate.bind('<Button-1>', lambda event: webbrowser.open("https://www.paypal.me/daradan?locale.x=ru_RU"))

version = ttk.Label(mainframe, text='v0.2(20200627)')
version.grid(column=2, row=13, sticky=(W, E), columnspan=3)
version.bind('<Button-1>', changelog)

for child in mainframe.winfo_children():
    child.grid_configure(padx=0, pady=2)

root.mainloop()
