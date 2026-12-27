# Счётчик LOFF

Здесь считается, сколько копий [LOFF](https://github.com/Lernoff/loff-tablet) сейчас в работе.

Раз в день LOFF скачивает отсюда файл в два байта с датой в названии, раз в неделю и раз в месяц ещё по одному,
а при первом запуске файл `new-…`. Копия, которой больше недели и которая работала хотя бы в три дня из последних
семи, раз в неделю скачивает ещё файл `steady-…`: так видно, сколько людей остаются с LOFF. GitHub показывает, сколько
раз файл скачали. Это число и есть вся статистика.

- В запросе нет имени, номера компьютера, настроек и действий. Отличить одну копию от другой нельзя.
- В запросе есть версия LOFF. Как при любом запросе, GitHub видит IP-адрес; автор LOFF его не видит.
- В какие дни LOFF работал, знает только сама копия, в файле `count.txt` на том компьютере. Сюда это не уходит.
- Отключается в LOFF: «Система» → «Считать меня среди активных».

`downloads.csv` хранит, сколько раз скачали каждый выпуск LOFF, по дням.

---

# LOFF counter

This repository counts how many copies of [LOFF](https://github.com/Lernoff/loff-tablet) are in use.

Once a day LOFF downloads a file of two bytes named after the date, one more each week and each month, and a `new-…`
file on its first start. A copy that is more than a week old and was in use on at least three of the last seven days
downloads one more file a week, `steady-…`: it shows how many people stay with LOFF. GitHub shows how often a file was
downloaded. That number is all the statistics there is.

- The request holds no name, no computer ID, no settings and no actions. One copy cannot be told from another.
- The request carries the version of LOFF. As with any request, GitHub sees the IP address; the author of LOFF does not.
- On which days LOFF was in use is known only to the copy itself, in `count.txt` on that computer. It is not sent here.
- To turn it off in LOFF: System → Count me as active.

`downloads.csv` keeps how often each release of LOFF was downloaded, day by day.
