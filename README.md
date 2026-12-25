# Счётчик LOFF

Здесь считается, сколько копий [LOFF](https://github.com/Lernoff/loff-tablet) сейчас в работе.

Раз в день LOFF скачивает отсюда файл в два байта с датой в названии, раз в неделю и раз в месяц ещё по одному,
а при первом запуске файл `new-…`. GitHub показывает, сколько раз файл скачали. Это число и есть вся статистика.

- В запросе нет имени, номера компьютера, настроек и действий. Отличить одну копию от другой нельзя.
- В запросе есть версия LOFF. Как при любом запросе, GitHub видит IP-адрес; автор LOFF его не видит.
- Отключается в LOFF: «Система» → «Считать меня среди активных».

`downloads.csv` хранит, сколько раз скачали каждый выпуск LOFF, по дням.

---

# LOFF counter

This repository counts how many copies of [LOFF](https://github.com/Lernoff/loff-tablet) are in use.

Once a day LOFF downloads a file of two bytes named after the date, one more each week and each month, and a `new-…`
file on its first start. GitHub shows how often a file was downloaded. That number is all the statistics there is.

- The request holds no name, no computer ID, no settings and no actions. One copy cannot be told from another.
- The request carries the version of LOFF. As with any request, GitHub sees the IP address; the author of LOFF does not.
- To turn it off in LOFF: System → Count me as active.

`downloads.csv` keeps how often each release of LOFF was downloaded, day by day.
