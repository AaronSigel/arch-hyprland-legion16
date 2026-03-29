<h1 align="center">arch-hyprland-legion16</h1>
<p align="center">
  Dotfiles-конфигурация Hyprland для Arch Linux на Lenovo Legion 16
</p>

<p align="center">
  <img alt="Arch Linux" src="https://img.shields.io/badge/Arch%20Linux-1a1a1a?style=for-the-badge&logo=arch-linux&logoColor=1793D1">
  <img alt="Hyprland" src="https://img.shields.io/badge/Hyprland-1a1a1a?style=for-the-badge&logo=wayland&logoColor=58E1FF">
  <img alt="Waybar" src="https://img.shields.io/badge/Waybar-1a1a1a?style=for-the-badge&logo=gtk&logoColor=C0392B">
  <img alt="License MIT" src="https://img.shields.io/badge/License-MIT-1a1a1a?style=for-the-badge&logoColor=2EA043&color=1a1a1a">
</p>

Персональная конфигурация `Hyprland` для `Arch Linux`, собранная под `Lenovo Legion 16`. Репозиторий включает сам оконный менеджер, `Waybar`, `hypridle`, `hyprlock`, `hyprpaper` и набор пользовательских shell/python-скриптов для питания, сети, VPN, обоев, записи экрана и быстрых системных действий.

## Скриншоты

### Главный экран

![Main screen](./screenshots/main-screen.png)

### Меню приложений

![Apps menu](./screenshots/apps-menu.png)

### Fastfetch

![Fastfetch](./screenshots/fastfetch.png)

## Особенности

- `Hyprland` с основным layout `dwindle` и быстрым переходом в `master`
- компактные gaps, скругления и тёмно-красная акцентная схема без blur и shadow
- `Waybar` с двумя layout-вариантами: `mpris` или заголовок активного окна
- меню и системные действия через `Waybar`, `rofi` и `wofi`
- кастомные модули для микрофона, VPN, сна и статуса Lenovo Legion
- скрипты для автообоев, яркости, скриншотов, screen recording, сети и энергосбережения

## Состав

- `hypr` — конфиги `Hyprland`, `hypridle`, `hyprlock`, `hyprpaper`
- `waybar` — layout-файлы, модули, стили и XML-меню
- `rofi` — entrypoint для launcher-а
- `scripts` — пользовательские утилиты из `.local/bin`
- `hyprlock` — фон для lockscreen

## Горячие клавиши

- `SUPER + ;` — `alacritty`
- `SUPER + E` — `thunar`
- `SUPER + N` — `firefox`
- `SUPER + R` — launcher
- `SUPER + V` — clipboard menu
- `SUPER + L` — lock screen
- `SUPER + SPACE` — show/hide `Waybar`
- `SUPER + CTRL + SPACE` — switch `Waybar` layout
- `Print` / `Shift + Print` — screenshots
- `Ctrl + Print` — screen recording

Полный список находится в `hypr/.config/hypr/configs/binds.conf`.

## Установка

```bash
sudo pacman -S stow
git clone AaronSigel/arch-hyprland-legion16 ~/arch-hyprland-legion16
cd ~/arch-hyprland-legion16
stow hypr waybar rofi scripts hyprlock -t ~
```

После развёртывания:

```bash
hyprctl reload
```

## Зависимости

Ниже перечислены основные программы и инструменты, на которых держится эта конфигурация.

<table align="center">
  <tr>
    <th>Компонент</th>
    <th>Проект</th>
  </tr>
  <tr>
    <td>Дистрибутив Linux</td>
    <td><a href="https://archlinux.org/">Arch Linux</a></td>
  </tr>
  <tr>
    <td>Оконный менеджер</td>
    <td><a href="https://github.com/hyprwm/Hyprland">Hyprland</a></td>
  </tr>
  <tr>
    <td>Панель</td>
    <td><a href="https://github.com/Alexays/Waybar">Waybar</a></td>
  </tr>
  <tr>
    <td>Экран блокировки</td>
    <td><a href="https://github.com/hyprwm/hyprlock">hyprlock</a></td>
  </tr>
  <tr>
    <td>Idle-демон</td>
    <td><a href="https://github.com/hyprwm/hypridle">hypridle</a></td>
  </tr>
  <tr>
    <td>Демон обоев</td>
    <td><a href="https://github.com/hyprwm/hyprpaper">hyprpaper</a></td>
  </tr>
  <tr>
    <td>Уведомления</td>
    <td><a href="https://github.com/ErikReider/SwayNotificationCenter">SwayNC</a></td>
  </tr>
  <tr>
    <td>Launcher</td>
    <td><a href="https://github.com/davatorium/rofi">Rofi</a> / <a href="https://hg.sr.ht/~scoopta/wofi">Wofi</a></td>
  </tr>
  <tr>
    <td>Терминал</td>
    <td><a href="https://github.com/alacritty/alacritty">Alacritty</a></td>
  </tr>
  <tr>
    <td>Файловый менеджер</td>
    <td><a href="https://gitlab.xfce.org/xfce/thunar">Thunar</a></td>
  </tr>
  <tr>
    <td>Сетевой стек</td>
    <td><a href="https://networkmanager.dev/">NetworkManager</a></td>
  </tr>
  <tr>
    <td>Профили питания</td>
    <td><a href="https://gitlab.freedesktop.org/upower/power-profiles-daemon">power-profiles-daemon</a></td>
  </tr>
  <tr>
    <td>Инструменты буфера обмена</td>
    <td><a href="https://github.com/bugaevc/wl-clipboard">wl-clipboard</a>, <a href="https://github.com/Linus789/wl-clip-persist">wl-clip-persist</a>, <a href="https://github.com/sentriz/cliphist">cliphist</a></td>
  </tr>
  <tr>
    <td>Управление мультимедиа</td>
    <td><a href="https://github.com/altdesktop/playerctl">playerctl</a></td>
  </tr>
  <tr>
    <td>Управление яркостью</td>
    <td><a href="https://github.com/Hummer12007/brightnessctl">brightnessctl</a></td>
  </tr>
  <tr>
    <td>Скриншоты</td>
    <td><a href="https://gitlab.freedesktop.org/emersion/grim">grim</a> + <a href="https://github.com/emersion/slurp">slurp</a></td>
  </tr>
  <tr>
    <td>Управление звуком</td>
    <td><a href="https://freedesktop.org/software/pipewire/wireplumber/">WirePlumber / wpctl</a>, <a href="https://freedesktop.org/software/pulseaudio/pavucontrol/">pavucontrol</a></td>
  </tr>
  <tr>
    <td>Bluetooth-инструменты</td>
    <td><a href="https://github.com/blueman-project/blueman">Blueman</a></td>
  </tr>
  <tr>
    <td>Калькулятор</td>
    <td><a href="https://github.com/Qalculate/libqalculate">Qalculate</a></td>
  </tr>
  <tr>
    <td>Развёртывание dotfiles</td>
    <td><a href="https://www.gnu.org/software/stow/">GNU Stow</a></td>
  </tr>
  <tr>
    <td>Среда выполнения скриптов</td>
    <td><a href="https://www.python.org/">Python 3</a></td>
  </tr>
</table>

Опциональные инструменты:

- `gammastep-indicator`
- `nwg-look`
- `powertop`
- `nvtop`

## Целевое окружение

- `Arch Linux`
- `Hyprland` как основная Wayland-сессия
- `systemd`
- `NetworkManager` и `nmcli`
- ноутбук `Lenovo Legion`
- встроенный high-DPI экран и внешний монитор по `HDMI`

## Что нужно адаптировать

- имена и режимы мониторов в `hypr/.config/hypr/configs/monitors.conf` и `scripts/.local/bin/reset_monitors`
- `BAT0` и `ADP0` в `waybar/.config/waybar/modules.jsonc`
- `~/.config/.face.jpg` для `hyprlock`
- директорию с обоями и `rofi` theme в `scripts/.local/bin/auto_walls/_lib.py`
- XDG-пути в `hypr/.config/hypr/configs/environ.conf`
- автозапуск и бинды приложений вроде `thunar`, `firefox`, `alacritty`, `blueman-manager`, `pavucontrol`
- `legion_*`-скрипты, если устройство не использует совместимые `ideapad_acpi` / `legion_laptop` интерфейсы
- VPN workflow, если вы не используете профили `NetworkManager`

## Известные ограничения

- конфиг частично привязан к `Lenovo Legion`
- часть скриптов зависит от `NetworkManager`, `nmcli` и Wayland-утилит
- `auto_walls` использует локальные директории-кандидаты и может потребовать ручной настройки
- в репозитории нет bootstrap-скрипта для автоматической установки всех зависимостей

## Лицензия

Проект распространяется под лицензией `MIT`. См. [LICENSE](./LICENSE).
