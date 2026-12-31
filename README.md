<p align="center">
  <img src="docs/assets/logo.svg" alt="Awesome KeePass Projects logo" width="200"/>
</p>

<h1 align="center">Awesome KeePass Projects</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"/></a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-CC0%201.0-lightgrey" alt="License: CC0 1.0"/>
  </a>
  <a href="https://github.com/lgg/awesome-keepass/commits/main">
    <img src="https://img.shields.io/github/last-commit/lgg/awesome-keepass" alt="Last Commit"/>
  </a>
  <a href="contributing.md">
    <img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs Welcome"/>
  </a>
</p>

> A curated list of KeePass clients, plugins, libraries, tools, security research, and documentation.

KeePass is a password manager ecosystem built around encrypted local database files. This list curates clients, libraries, plugins, tools, security research, and documentation for KeePass-compatible projects.

Projects are listed for discovery, not as security endorsements. Review source code, maintenance, and permissions before using real credentials. Import and export utilities may produce unencrypted files; handle them with care. Historical projects are listed in [deprecated.md](./deprecated.md).

## Contents

- [Clients](#clients)
  - [Cross-platform Clients](#cross-platform-clients)
  - [Windows Clients](#windows-clients)
  - [macOS Clients](#macos-clients)
  - [Web Clients](#web-clients)
  - [iOS Clients](#ios-clients)
  - [Android Clients](#android-clients)
  - [Browser Extensions](#browser-extensions)
  - [Other Clients](#other-clients)
- [API Libraries](#api-libraries)
- [Plugins](#plugins)
  - [Backup and Synchronization](#backup-and-synchronization)
  - [Database Unlocking and Encryption](#database-unlocking-and-encryption)
  - [OTP and Passkeys](#otp-and-passkeys)
  - [Password Generation and Health](#password-generation-and-health)
  - [Auto-Type and Search](#auto-type-and-search)
  - [Browser and Application Integration](#browser-and-application-integration)
  - [Import and Export Plugins](#import-and-export-plugins)
  - [Themes and Icons](#themes-and-icons)
  - [KeeWeb Plugins](#keeweb-plugins)
  - [Entry Management and Interface](#entry-management-and-interface)
- [Tools](#tools)
  - [Database Comparison and Merge](#database-comparison-and-merge)
  - [Backup and File Synchronization](#backup-and-file-synchronization)
  - [Migration and Conversion](#migration-and-conversion)
  - [Launchers and Desktop Integration](#launchers-and-desktop-integration)
  - [Credential Integration and Automation](#credential-integration-and-automation)
  - [Scripting and Developer Tools](#scripting-and-developer-tools)
  - [Packaging and Deployment](#packaging-and-deployment)
  - [Other Utilities](#other-utilities)
- [Security](#security)
- [Docs and Articles](#docs-and-articles)
  - [Docs and Articles RU](#docs-and-articles-ru)

## Clients

### Cross-platform Clients

- [KeePass](https://keepass.info/download.html) - Original KeePass client for Windows, also runs on Mono. ([SourceForge](https://sourceforge.net/projects/keepass/), [unofficial source mirror](https://github.com/dlech/KeePass2.x))
- [KeePassXC](https://github.com/keepassxreboot/keepassxc) - Cross-platform community fork of KeePass. ([website](https://keepassxc.org/))
- [KeeWeb](https://github.com/keeweb/keeweb) - Desktop and web password manager compatible with KeePass. ([website](https://keeweb.info/))
- [KeeWeb Next](https://github.com/yanqingwang/keeweb-next) - Early-stage community-maintained KeeWeb continuation with KDBX support, KeePassXC-Browser native messaging integration, passkey registration and sign-in support, and macOS/Tauri desktop builds.
- [KeePassium](https://github.com/keepassium/KeePassium) - Open-source commercial password manager for iOS and macOS with a free tier. ([website](https://keepassium.com/), [App Store](https://apps.apple.com/app/keepassium-keepass-passwords/id1435127111))
- [Strongbox](https://github.com/strongbox-password-safe/Strongbox) - Source-available commercial password manager for iOS and macOS with a free tier. ([website](https://strongboxsafe.com/), [App Store](https://apps.apple.com/app/strongbox-password-manager/id897283731))
- [AuthPass](https://github.com/authpass/authpass) - Password manager based on Flutter for all platforms with KeePass 2.x compatibility.
- [KeePass Electron](https://github.com/IlyaPomaskin/KeePass-electron) - Desktop HTML5 client for KeePass 2 databases.
- [OneKeePass](https://github.com/OneKeePass/desktop) - KeePass-compatible password manager for macOS, Linux, and Windows.
- [KeeStone](https://github.com/lyj404/keestone) - Cross-platform Flutter password manager for Windows, Linux, macOS and Android supporting KDBX 3.x and 4.x, WebDAV sync, TOTP, and biometric unlock; macOS builds have limited device testing.
- [PassXYZ.Vault2](https://github.com/passxyz/Vault2) - KeePass-compatible client built with .NET MAUI.
- [wxKeePass](https://github.com/ssrlive/wxKeePass) - Rust and wxWidgets KeePass database manager.
- [KeyNest](https://github.com/MoshiNop/KeyNest) - Flutter password manager with native KDBX 3.1 and 4.x support.
- [Keyrust](https://github.com/downlevel/keyrust) - Early-stage Rust and Tauri desktop client for KDBX; keep backups when evaluating it.
- [RustPass](https://github.com/laurentvv/RustPass) - Rust desktop and command-line password manager supporting KDBX 3.1 and 4.1.
- [Vigil](https://github.com/Earu/Vigil) - KDBX password manager with browser integration and biometric unlocking options.
- [KDBX Vault](https://github.com/BigToEstDev/kdbx-vault) - Early-stage Android and desktop client using the kdbx-core engine.
- [KeeRust](https://github.com/luotyzl/KeeRust) - Tauri and Rust rewrite of the KeeWeb desktop application.
- [Vaulty](https://github.com/jolovicdev/vaulty) - Offline Windows and Linux client for KDBX 3.1 and 4.
- [OpenVireo](https://github.com/openvireo/openvireo) - Early-stage KeePassXC fork for Windows, macOS and Linux with local KDBX support and optional encrypted vault synchronization. ([website](https://openvireo.com/), [self-hosted sync server](https://github.com/openvireo/openvireo-sync-server), [iOS, closed-source](https://apps.apple.com/app/id6832415350), [browser extension](https://github.com/openvireo/openvireo-browser))

### Windows Clients

- [ModernKeePass](https://github.com/wismna/ModernKeePass) - KDBX password manager for the Windows Store.
- [KeePass4D](https://github.com/evpobr/KeePass4D) - Delphi password manager with KDBX support.
- [ZKeypass](https://github.com/zapps-ltd/ZKeypass) - Portable KDBX client for Windows with an emphasis on screen-reader accessibility.
- [Mikoshi](https://github.com/ElmTran/mikoshi) - Keyboard-first Windows client that opens and saves KDBX files.
- [Vaultline](https://github.com/evega85/vaultline) - Minimal Windows client for KDBX 4 with search and Auto-Type.
- [YaoShiWo](https://github.com/liwg1/yaoshiwo) - Local Windows client that reads and writes KeePass databases.
- [keepassity](https://github.com/simplenty/keepassity) - WinUI 3 and Rust client with WebDAV synchronization.
- [VaultPeer](https://github.com/mHamzaIqbal1998/VaultPeer-Desktop) - Windows KDBX client with peer-to-peer synchronization. ([Android](https://github.com/mHamzaIqbal1998/VaultPeer-Mobile), [sync node](https://github.com/mHamzaIqbal1998/VaultPeer-ServerNode), [project site](https://github.com/mHamzaIqbal1998/VaultPeer))

### macOS Clients

See also KeePassium and Strongbox in [Cross-platform Clients](#cross-platform-clients).

- [MacPass](https://github.com/MacPass/MacPass) - Native macOS KeePass client. ([website](https://macpass.app/))
- [KyPass Companion](https://kyuran.be/software/kypass4mac/) - Legacy closed-source macOS KeePass client; see KyPass 4 for the newer iOS and Apple silicon macOS app. ([Mac App Store](https://apps.apple.com/us/app/kypass/id555293879?mt=12))
- [KeeForge](https://github.com/KeeForge/KeeForge) - Native iPhone, iPad and Mac client (public beta; KDBX 3.1 read-only, KDBX 4 read/write).
- [Latchkee](https://github.com/ram-govi/latchkee) - Sandboxed macOS viewer for KDBX 4 with Touch ID unlocking.
- [Kept](https://github.com/rbxrootx/kept) - Read-only native macOS viewer with TOTP and live reload.
- [Hush (daviidltp)](https://github.com/daviidltp/hush) - Beta native SwiftUI KDBX client; upstream notes no external security audit.
- [HUSH (AntonioScirica)](https://github.com/AntonioScirica/HUSH) - Independent macOS and iPhone client using a Swift KDBX 4 core.

### Web Clients

- [Bypass Web](https://github.com/yaroshevych/bypass/tree/main/web) - Offline browser-based KeePass client distributed as a standalone HTML file, with KDBX 3.x and 4.x support.
- [Kee Vault](https://github.com/kee-org/keevault) - Web browser password manager that encrypts databases with the KeePass storage format before synchronization. ([Kee Vault 2](https://github.com/kee-org/keevault2))
- [KeeWebX](https://github.com/gynet/keewebx) - Browser-based KDBX 4 client with offline support.
- [KeePassNC](https://github.com/StudioCuda/KeePassNC) - Nextcloud integration for editing KDBX databases in the browser.
- [KeePass Web](https://github.com/keepass-web/source-application) - Local browser-based KDBX client with its own cryptographic implementation.
- [Keenext](https://github.com/keenext/keenext) - Early-stage Nextcloud extension for opening and editing KDBX databases in the browser.
- [Tresor](https://github.com/techflow-it/tresor) - Single-file browser client implementing KDBX 3.1 and 4; independent cryptographic implementation not audited.

### iOS Clients

See also KeePassium and Strongbox in [Cross-platform Clients](#cross-platform-clients), and KeeForge in [macOS Clients](#macos-clients).

- [KyPass 4](https://kyuran.be/software/kypass/) - Closed-source password manager for iPhone, iPad and Apple silicon Macs. ([App Store](https://apps.apple.com/us/app/kypass-keepass-in-sync/id1258708743))
- [KeePass Touch](https://apps.apple.com/app/keepass-touch/id966759076) - KeePass-compatible password manager for iPhone and iPad; current official public source repository not verified.
- [OneKeePass](https://github.com/OneKeePass/mobile) - KeePass-compatible mobile password manager for iOS and Android.
- [SwiftFastPass](https://github.com/HuChengzhen/SwiftFastPass) - Native iOS password manager using KeePassKit for KDBX support.
- [SaveKey](https://github.com/Solo-in-Code/SaveKey-for-Iphone) - Native iPhone client for opening and editing existing KDBX files.
- [PassPouch](https://github.com/alzimerahmed/PassPouch) - KeePassium fork with KDBX support and watchOS companion.

### Android Clients

See also OneKeePass in [iOS Clients](#ios-clients) and KeeStone in [Cross-platform Clients](#cross-platform-clients), both of which support Android.

- [Keepass2Android](https://github.com/PhilippC/keepass2android) - Password manager app for Android. ([Google Play](https://play.google.com/store/apps/details?id=keepass2android.keepass2android))
- [KeePassDroid](https://github.com/bpellin/keepassdroid) - KeePass implementation for Android. ([Google Play](https://play.google.com/store/apps/details?id=com.android.keepass))
- [KeePassDX](https://github.com/Kunzisoft/KeePassDX) - KeePass password manager for Android. ([Google Play](https://play.google.com/store/apps/details?id=com.kunzisoft.keepass.free))
- [KeePassGo](https://github.com/Al3x1n0/KeePassGo) - Flutter-based KeePass client for Android and iOS, supporting KDBX 3.1/4.x, WebDAV and SFTP synchronization, biometric unlock, autofill, and TOTP. ([Google Play](https://play.google.com/store/apps/details?id=io.github.al3x1n0.keepassmobile))
- [TinyKeePass](https://github.com/sorz/TinyKeePass) - Simple read-only KeePass Android app written in Java and Kotlin.
- [KeePassVault](https://github.com/aivanovski/keepassvault) - KeePass password manager for Android. ([F-Droid](https://f-droid.org/packages/com.ivanovsky.passnotes/))
- [KashPass](https://github.com/OneKashLabs/KashPass) - Offline Android KeePass client supporting KDBX 4/4.1, biometric unlock, entry editing and Android Storage Access Framework. No INTERNET permission.
- [JKeePass](https://play.google.com/store/apps/details?id=org.j_keepass) - Android KeePass client listed on Google Play and the official downloads page; public source repository not verified.
- [KeepassA](https://github.com/AriaLyy/KeepassA) - Android client based on the KeePass database format.
- [Vault](https://github.com/arsvechkarev/Vault) - Android password manager based on the KDBX format.
- [Snaplock](https://github.com/erenmalkoc/snaplock-v2) - Android KDBX client with support for nested groups, attachments, key files and TOTP.
- [KeeBerry](https://github.com/keeberry/keeberry) - Lightweight Android KDBX client.
- [Vaultix](https://github.com/Chaniug/Vaultix) - Android client supporting local KDBX 4 and Bitwarden-compatible remote vaults.
- [aikotoba](https://github.com/wanderwildwood/aikotoba) - Password and OTP manager for Kompakt using KDBX 3 and 4.

### Browser Extensions

- [Kee](https://github.com/kee-org/browser-addon) - Browser add-on for linking Firefox and Chrome to Kee Vault or KeePass.
- [KeePassXC-Browser](https://github.com/keepassxreboot/keepassxc-browser) - Browser extension for using KeePassXC with Chrome and Firefox.
- [QuickKee](https://github.com/LotemAm/quickkee) - Chrome MV3 extension for local and cloud-hosted KDBX databases. ([Chrome Web Store](https://chromewebstore.google.com/detail/quickkee/jngjnmfmodbiogpcadigjcflkbkhfnfb))
- [KeePass/MacPass Helper](https://github.com/belaviyo/keepass-macpass-helper) - Browser integration for KeePass, MacPass, and KeePassXC, also known as KeePassHelper.
- [KeeForm](https://github.com/keeform/keeform) - Browser form-filling integration via KeePass URL overrides. ([website](https://keeform.github.io/pages/))
- [URL in Title Bar](https://github.com/erichgoldman/add-url-to-window-title) - Browser extension adding the current URL to window titles for Auto-Type matching.
- [Cycle Input Focus Plus](https://addons.mozilla.org/en-US/firefox/addon/cycle-input-focus-plus/) - Firefox shortcuts for moving between form fields during Auto-Type.
- [Tusk](https://github.com/subdavis/Tusk) - KeePass-compatible browser extension for direct KDBX access.
- [KeePassFerry](https://github.com/KeePassFerry/KeePassFerry) - KeePass 2 browser extension and Windows plugin using Native Messaging.
- [qute-keepassxc](https://github.com/ususdei/qute-keepassxc) - Qutebrowser userscript for filling credentials and TOTP codes via the KeePassXC browser protocol.

### Other Clients

- [GNOME Secrets](https://gitlab.gnome.org/World/secrets) - GNOME password manager for Linux using KeePass databases. ([website](https://apps.gnome.org/en/Secrets/))
- [Bypass](https://github.com/yaroshevych/bypass) - Modern terminal secrets manager for KeePass KDBX 3.x and 4.x vaults on Linux and macOS.
- [kpcli](https://kpcli.sourceforge.io/) - Command-line interface for KeePass 1.x and 2.x database files.
- [KeePassTouch](https://github.com/DannyGB/KeePassTouch) - KeePass client for Ubuntu Touch.
- [passhole](https://github.com/Evidlo/passhole) - Command-line password manager inspired by pass.
- [keepmenu](https://github.com/firecat53/keepmenu) - Dmenu, Rofi, and Wofi-style frontend for auto-type and managing KeePass databases.
- [Pastilda](https://www.crowdsupply.com/third-pin/pastilda) - Open-source hardware password manager that works with KeePass 2.x databases and emulates a USB keyboard. ([legacy source](https://github.com/thirdpin/pastilda), [Bitbucket archive lookup](https://web.archive.org/web/*/https://bitbucket.org/thirdpin_team/pastilda))
- [kdbxviewer](https://github.com/luelista/kdbxviewer) - Command-line tool for viewing KeePass 2 database files.
- [KeePassHO](https://github.com/aimilin6688/KeePassHO) - KeePass client for HarmonyOS.
- [kdbx](https://github.com/daxartio/kdbx) - Command-line client for KeePass databases.
- [keydex](https://github.com/shikaan/keydex) - Terminal client for KeePass databases.
- [keepass-mode](https://github.com/ifosch/keepass-mode) - Emacs mode for opening KeePass databases.
- [kpmenu](https://github.com/AlessioDP/kpmenu) - Dmenu and Rofi frontend for KeePass.
- [qubes-keepass](https://github.com/codewhitesec/qubes-keepass) - Rofi frontend for KeePassXC on Qubes OS.
- [rkeep](https://github.com/leaty/rkeep) - Persistent KeePass backend with support for terminal menu frontends.
- [keepass-cli-rs](https://github.com/fuyu0425/keepass-cli-rs) - Rust command-line client with Emacs integration.
- [kpxhs](https://github.com/akazukin5151/kpxhs) - Interactive terminal viewer for KeePass databases.
- [pw](https://github.com/sschmid/pw-terminal-password-manager) - Fzf-based terminal password manager with KeePassXC integration.
- [KDBXStudio](https://github.com/cumakurt/kdbxstudio) - Qt6 Linux client for KDBX 4 with KeePassXC-Browser integration.
- [elkee](https://github.com/KeyWeeUsr/elkee) - Native KeePass client for Emacs.
- [keetui](https://github.com/sircraig/keetui) - Terminal interface for KeePass-compatible databases.
- [keepasst](https://github.com/rpmodell/keepasst) - Terminal password manager for KeePass 2.
- [keylane](https://github.com/alexpomsft/keylane) - Keyboard-oriented Linux/Wayland KDBX client.
- [KeePassGo](https://github.com/techyang/KeePassGo) - Go and Qt implementation of KeePass.
- [keetui (Go)](https://github.com/rmarchei/keetui) - Go terminal interface for KDBX databases.
- [KeePass Keyboard for Sailfish OS](https://github.com/solboki/keepass-kbd) - Keyboard layout integrating a local KeePass database.
- [Passlane](https://github.com/Northern-Peaks-Development/passlane) - Command-line password manager and authenticator using KeePass databases.

## API Libraries

For the Java library and command-line utility keepassmerge, see [Database Comparison and Merge](#database-comparison-and-merge).

- [pykeepass](https://github.com/libkeepass/pykeepass) - Python library for interacting with KeePass databases with KDBX3 and KDBX4 support.
- [kdbxweb](https://github.com/keeweb/kdbxweb) - High-performance TypeScript library for reading and writing KeePass 2 databases in Node.js and browsers.
- [keepass-rs](https://github.com/sseemayer/keepass-rs) - Rust library for reading KeePass database files.
- [keepass.io](https://github.com/snapserv/keepass.io) - Node.js library for reading and writing KeePass databases.
- [KeePassKit](https://github.com/MacPass/KeePassKit) - Objective-C framework for loading, storing, and manipulating KeePass databases.
- [KeePassJava2](https://github.com/jorabin/KeePassJava2) - Java API for reading and writing KeePass 2.x databases and reading KeePass 1.x databases.
- [openkeepass](https://github.com/cternes/openkeepass) - Java library for reading and writing KeePass 2.x database files.
- [kotpass](https://github.com/keemobile/kotpass) - Kotlin library for reading and writing KDBX 3.x and 4.x files.
- [kdbx.dart](https://github.com/authpass/kdbx.dart) - Dart implementation of the KeePass database format.
- [KPCLib](https://github.com/passxyz/KPCLib) - .NET Standard 2.0 build of KeePassLib.
- [KDBXKit](https://github.com/shadone/KDBXKit) - Swift library for reading and writing KDBX 4 databases.
- [rust-kpdb](https://github.com/sru-systems/rust-kpdb) - Rust library for reading and writing KeePass 2 and KeePassX databases.
- [File-KDBX](https://github.com/chazmcgarvey/File-KDBX) - Perl library for encrypted KDBX databases.
- [kdbx-placeholders](https://github.com/kee-org/kdbx-placeholders) - Library for resolving KDBX placeholders.
- [kprpc](https://github.com/kee-org/kprpc) - JavaScript implementation of a KeePassRPC server.
- [keepassxc-proxy-access](https://github.com/purejava/keepassxc-proxy-access) - Java library for KeePassXC proxy integration.
- [gkpxc](https://github.com/xakep666/gkpxc) - Go client for KeePassXC browser integration.
- [File-KDBX-XS](https://github.com/chazmcgarvey/File-KDBX-XS) - Native performance extension for the Perl File::KDBX library.
- [gokeepasslib](https://github.com/tobischo/gokeepasslib) - Go library for reading and writing KeePass 2 databases.
- [kdbxtool](https://github.com/coreyleavitt/kdbxtool) - Typed Python library for reading and writing KDBX databases.
- [KeePassPHP](https://github.com/shkdee/KeePassPHP) - PHP library for reading KDBX files.
- [libkeepass (C++)](https://github.com/kindahl/libkeepass) - C++ library for importing and exporting KeePass databases.
- [keepass-dotnet](https://github.com/pidamg/keepass-dotnet) - .NET library for reading and writing KDBX databases.
- [PlgxUnpacker.NET](https://github.com/cristianst85/PlgxUnpacker.NET) - Library for unpacking KeePass plugin packages.
- [keepass (Crystal)](https://github.com/lipanski/keepass) - Crystal parser for KDBX 2 and 3.
- [KeePassNetStandard](https://github.com/TimothyByrd/KeePassNetStandard) - .NET Standard port of KeePassLib.
- [KeePass.Extensions.Configuration](https://github.com/adamfisher/KeePass.Extensions.Configuration) - KeePass configuration provider for Microsoft.Extensions.Configuration.
- [KeePass developer extensions](https://github.com/andrew-schofield/keepass2-developerextensions) - Helpers for KeePass 2 plugin development.
- [kdbx.rb](https://github.com/rumtid/kdbx.rb) - Ruby library for KDBX.
- [python_keepass_http](https://github.com/cyrbil/python_keepass_http) - Python client library for the KeePassHTTP API.
- [go_keepasshttp](https://github.com/cyrbil/go_keepasshttp) - Go client library for the KeePassHTTP API.
- [File-KeePass-KDBX](https://github.com/chazmcgarvey/File-KeePass-KDBX) - Perl KeePass database interface backed by File::KDBX.
- [File-KeePass-Agent-KDBX](https://github.com/chazmcgarvey/File-KeePass-Agent-KDBX) - KeePass 2 agent library for Perl.
- [KeePassSharp](https://github.com/nanney54/KeePassSharp) - Experimental .NET implementation of the KDBX format.
- [python-keepassxc-browser](https://github.com/hrehfeld/python-keepassxc-browser) - Python library for the KeePassXC browser API.
- [KeePassJava2-REDUX](https://github.com/ng-23/KeePassJava2-REDUX) - Fork of KeePassJava2 focused on maintaining its core features.
- [keepassxc-go](https://github.com/MarkusFreitag/keepassxc-go) - Go library and CLI for interacting with KeePassXC through its Unix socket.
- [keepass_kpscript](https://github.com/Muriel-Salvan/keepass_kpscript) - Ruby interface to KeePass through KPScript.
- [kdbx-core](https://github.com/BigToEstDev/kdbx-core) - Early-stage Rust KDBX 4 engine.
- [keepass-core](https://github.com/Marmaladesoul/keepass-core) - Rust library for KDBX 3 and 4 round-trip operations and three-way merge.
- [libkeepass-directory-helper](https://github.com/dawinaj/libkeepass-directory-helper) - Header-only helper for navigating libkeepass entry and group trees.
- [xp-forge KeePass](https://github.com/xp-forge/keepass) - PHP library for read access to KeePass database files.
- [keepassxc-async](https://github.com/just-max/python-keepassxc-async) - Asyncio-compatible Python client for the KeePassXC browser protocol.

## Plugins

### Backup and Synchronization

- [KeeAnywhere](https://github.com/Kyrodan/KeeAnywhere) - KeePass plugin that provides access to cloud storage providers.
- [KPSimpleBackup](https://github.com/marvinweber/KPSimpleBackup) - KeePass plugin for backing up KDBX files with advanced options.
- [KeePassOneDriveSync](https://github.com/KoenZomers/KeePassOneDriveSync) - Synchronizes KeePass databases with OneDrive and SharePoint.
- [Google Drive Sync](https://github.com/walterpg/google-drive-sync) - Google Drive synchronization for KeePass 2.
- [ProtonDriveSync](https://github.com/dhaven/ProtonDriveSync) - Access to database files stored on Proton Drive.
- [KeePassSync](https://github.com/mitchcapper/KeePassSync) - Database synchronization with remote storage providers.
- [KeeLiveSync](https://github.com/KeeLiveSync/KeeLiveSync) - Background database synchronization with OneDrive.
- [KeePassMasterSlaveSync](https://github.com/Angelelz/KeePassMasterSlaveSync) - Selective synchronization of groups or tagged entries between databases.
- [IOProtocolExt](https://keepass.info/help/v2/ioconnect.html) - Official extension for SCP, SFTP and FTPS on Windows.
- [B2Sync](https://github.com/zedseven/B2Sync) - Synchronizes databases with Backblaze B2 storage.
- [SimpleDatabaseBackup](https://github.com/jnko/SimpleDatabaseBackup) - Automatic database backups with minimal configuration.
- [SftpSync](https://sourceforge.net/projects/keepass-sftp-sync/) - SFTP and SCP database access.
- [DataBaseBackup](https://keepass.info/plugins.html#databasebackup) - Plugin for database backups; does not use the KeePass I/O infrastructure.
- [Yandex Disk Sync](https://github.com/ezyuzin/keepass_yandexdiscsync) - Database synchronization with Yandex Disk.
- [Hg.SecureShellSync](https://github.com/HgAlexx/Hg.SecureShellSync) - KeePass database synchronization over SFTP.

### Database Unlocking and Encryption

- [KeePassWinHello](https://github.com/sirAndros/KeePassWinHello) - KeePass 2 plugin for quick database unlock with Windows Hello biometrics.
- [WinHelloUnlock](https://github.com/Angelelz/WinHelloUnlock) - Database unlocking through Windows Hello.
- [LockAssist](https://github.com/Rookiestyle/LockAssist) - Additional database locking and unlocking options.
- [KeeChallenge-Modern](https://github.com/tdhayer/KeeChallenge-Modern) - Updated YubiKey challenge-response key provider.
- [Smart Certificate Key Provider](https://github.com/BodnarSoft/KeePass-Smart-Certificate-Key-Provider) - Database key provider using smart card certificates.
- [CertKeyProvider](https://github.com/markbott/CertKeyProvider) - Database key provider using Windows certificate store certificates.
- [KeePassPasskeyKeyProvider](https://github.com/brlumen/KeePassPasskeyKeyProvider) - Passkey-based database unlocking via Windows WebAuthn.
- [KeePassProtectedKeyStore](https://github.com/CSquared167/KeePassProtectedKeyStore) - Protected key store support for KeePass authentication keys.
- [KeePassRFID](https://github.com/leosac/keepassrfid) - RFID and NFC smart card key provider.
- [KeePass2Trezor](https://github.com/elebree/KeePass2Trezor) - Trezor hardware key provider.
- [SmartcardEncryptedKeyFile](https://github.com/episource/Keepass-SmartcardEncryptedKeyFile) - Smart card support for encrypted KeePass key files.
- [KeePassQuickUnlock](https://github.com/JanisEst/KeePassQuickUnlock) - Quick database re-opening with a partial password; review the security trade-offs before use.
- [Serpent Cipher](https://github.com/drizzt/KeePass-SerpentCipher) - Optional Serpent cipher for KeePass databases.
- [Salsa Cipher](https://github.com/sbennett1990/KeePass-SalsaCipher) - Optional Salsa20 database cipher for KeePass.
- [MultiCipher](https://github.com/titasraha/multicipher) - Optional dual-cipher encryption plugin; databases require compatible implementations.
- [KeePassAutoUnlock](https://github.com/jeremy-bourgin/KeePassAutoUnlock) - Opens a selected database at startup using Windows DPAPI-protected master key storage.
- [Token Engine Key Provider](https://github.com/digitronicnet/keepass-tokenengine-plugin) - Database key provider for digitronic Token Engine.
- [OtpKeyProv](https://keepass.info/plugins.html#otpkeyprov) - Database key provider based on OATH HOTP tokens.
- [WinKee](https://keepass.info/plugins.html#winkee) - Automates database opening using Windows DPAPI-protected credentials.
- [DoubleClueKeePassPlugin](https://keepass.info/plugins.html#doubleclue) - Multi-factor authentication integration with DoubleClue.
- [Multi Cert Key Provider](https://creativeit.eu/en/our-software/keepass-plugins/multi-cert-keyprovider-plugin/) - X.509 certificate-based database key provider for multiple users.
- [RSA Cert Key Provider](https://creativeit.eu/en/our-software/keepass-plugins/rsa-cert-keyprovider-plugin/) - RSA certificate-based key provider.
- [KeyManager](https://github.com/sbidy/KeePass-KeyManager) - Manages X.509 certificates for a shared database.
- [KeePerso](https://keepass.info/plugins.html#keeperso) - German electronic identity card integration.
- [Twofish Cipher](https://gogogadgetscott.info/keepass/twofishcipher/) - Alternative Twofish cipher; consider compatibility with other clients.
- [KeePass CertificateShortcutProvider](https://github.com/mlaily/KeePass-CertificateShortcutProvider) - Certificate-based alternative database unlocking.
- [Nitrokey KeePass Plugin](https://github.com/Nitrokey/nitrokey-keepass-plugin) - Nitrokey integration for KeePass.
- [KeeParanoia](https://sourceforge.net/projects/keeparanoia/) - Configures in-memory protection of KeePass fields.
- [KeePassFIDO2](https://github.com/MartinKolarik/KeePassFIDO2) - FIDO2-based database key provider.
- [KeePKCS11](https://github.com/Uotan/KeePKCS11) - PKCS#11 key provider for KeePass with cryptographic token support.
- [keepass-fido2](https://github.com/Helveg/keepass-fido2) - FIDO2 and Windows Hello database key provider.
- [RamzX Unlock](https://github.com/RamzXHQ/RamzX-Unlock) - Alpha Windows Hello integration for KeePass 2.60+.

### OTP and Passkeys

- [KeeTrayTOTP](https://github.com/KeeTrayTOTP/KeeTrayTOTP) - KeePass 2.x plugin for TOTP codes, including Steam TOTP support.
- [KeePassOTP](https://github.com/Rookiestyle/KeePassOTP) - KeePass 2 plugin for generating TOTP, HOTP, Steam, and legacy Yandex OTP codes.
- [KeePassPasskey](https://github.com/yusei36/KeePassPasskey) - Stores and retrieves passkeys in KeePass on Windows.
- [KeeOtp2](https://github.com/tiuub/KeeOtp2) - One-time password interface compatible with KeePass built-in OTP support.
- [TwoFactorQRCodeReader](https://sourceforge.net/projects/twofactorqrcodereader/) - Imports OTP parameters from QR codes.
- [iTanMaster](https://keepass.info/plugins.html#itanmaster) - Manages indexed transaction authentication numbers.
- [RamzX OTP](https://github.com/RamzXHQ/RamzX-OTP) - Alpha TOTP and HOTP plugin with QR import.

### Password Generation and Health

- [HIBP Offline Check](https://github.com/mihaifm/HIBPOfflineCheck) - KeePass plugin for checking passwords against Have I Been Pwned breach lists online or offline.
- [PasswordChangeAssistant](https://github.com/Rookiestyle/PasswordChangeAssistant) - Assists password changes and password profile synchronization.
- [KeePassDiceware](https://github.com/cmdwtf/KeePassDiceware) - Diceware-style passphrase generator.
- [KeePass2 Have I Been Pwned](https://github.com/andrew-schofield/keepass2-haveibeenpwned) - Checks passwords against Have I Been Pwned.
- [KP2faChecker](https://github.com/tiuub/KP2faChecker) - Indicates whether websites support two-factor authentication.
- [PasswordChangeReminder](https://github.com/tiuub/PasswordChangeReminder) - Configurable password change reminders.
- [PEDCalc](https://github.com/Rookiestyle/PEDCalc) - Calculates password expiration dates.
- [RuleBuilder](https://github.com/ihanson/KeePass-Rule-Builder) - Entry-specific password generation rules.
- [QualityHighlighter](https://github.com/sdrichter/QualityHighlighter) - Highlights entries based on password quality.
- [HaveIBeenPwnedKeePassPlugin](https://github.com/kapsiR/HaveIBeenPwnedKeePassPlugin) - Checks passwords against the Have I Been Pwned service.
- [Password Counter](https://sourceforge.net/projects/keepasspasswordcounter/) - Identifies entries sharing a password.
- [SentenceToPassword](https://github.com/topaz1008/SentenceToPassword) - Generates a password from a memorable sentence.
- [KeePassHIBP](https://github.com/JanisEst/KeePassHIBP) - Password breach checker integrated into entry and master-key dialogs; verify privacy behavior before use.
- [QualityColumn](https://keepass.info/plugins.html#qcol) - Adds password quality to the main entry list.
- [Pronounceable Password Generator](https://sourceforge.net/projects/pronouncepwgen/) - Optional generator for pronounceable passwords.
- [Readable Passphrase Generator](https://github.com/ligos/readablepassphrasegenerator) - Generates grammatical but nonsensical passphrases.
- [KeePassDPG](https://github.com/quinterojose/KeePassDPG) - Configurable dictionary-based password generator.
- [MarkTwain](https://github.com/tdriver/MarkTwain) - Word-based password generator.
- [Word Sequencer](https://github.com/fireout/keepasssequencer) - Word-based password generator listed in the official plugin catalog.
- [KeePass Diceware Generator](https://github.com/robinmalburn/keepass-diceware-generator) - Diceware password generator using EFF word lists.
- [KeePassPasswordPractice](https://github.com/Shayan-To/KeePassPasswordPractice) - Practice entering a selected entry's password.

### Auto-Type and Search

- [FluentPassFinder](https://github.com/yusei36/FluentPassFinder) - KeePass plugin with a fluent design search window for finding entries and triggering autotype.
- [KeePassQuery](https://github.com/Mikescher/KeePassQuery) - KeePass plugin for querying databases with SQL expressions.
- [AdvancedAutoType](https://github.com/Rookiestyle/AdvancedAutoType) - Additional Auto-Type features.
- [GlobalSearch](https://github.com/Rookiestyle/GlobalSearch) - Search across open KeePass databases.
- [KeePass QuickSearch](https://github.com/CennoxX/KeePass-QuickSearch) - Instant search interface for KeePass.
- [WebAutoType](https://sourceforge.net/projects/webautotype/) - URL-based matching for browser Auto-Type.
- [KPUInput](https://keepass.info/help/kb/autotype_wayland.html) - Official Auto-Type plugin for Linux Wayland sessions.
- [Character Copy](https://github.com/SketchingDev/Character-Copy) - Copies selected characters from entry passwords.
- [AutoTypeInputLanguage](https://github.com/NightDream2016/AutoTypeInputLanguage) - Switches the keyboard input language to English during Auto-Type.
- [AutoTypeExclude](https://github.com/michue/AutoTypeExclude) - Excludes entries from Auto-Type using window matching.
- [AutoTypeSplitter](https://github.com/xatupal/AutoTypeSplitter) - Splits Auto-Type sequences into separate parts.
- [Disambiguator](https://github.com/drventure/Disambiguator) - Additional application matching rules for Auto-Type.
- [PickCharsDeferred](https://github.com/xatupal/PickCharsDeferred) - Changes the behavior of the pick-characters Auto-Type placeholder.
- [PickCharsPlus](https://github.com/mar7t1n/KeePassPickCharsPlus) - Displays selected characters of entry fields.
- [AutoTypeEnabledColumn](https://github.com/DanStevens/AutoTypeEnabledColumnKeePassPlugin) - Adds an entry column showing Auto-Type status.
- [AutoTypeSearch](https://sourceforge.net/projects/autotypesearch/) - Searches entries for global Auto-Type.
- [HotKeyEnabler](https://sourceforge.net/projects/hotkeyenabler/) - Configures entry-specific Auto-Type hotkeys.
- [CheckPasswordBox](https://sourceforge.net/projects/checkpasswordbox/) - Helps avoid accidental Auto-Type into inappropriate fields.
- [AutoTypeShow](https://sourceforge.net/projects/autotypeshow/) - Displays the selected entry following Auto-Type.
- [ToggleableTCATO](https://github.com/CarrieForle/ToggleableTCATOKeePass) - Toggles two-channel Auto-Type obfuscation.
- [RdpAutoType](https://github.com/bogdandaja/RdpAutoType) - Auto-Type integration for remote desktop sessions.

### Browser and Application Integration

- [KeePassHTTP](https://github.com/alan-null/keepasshttp) - Legacy KeePass plugin for browser integration over HTTP; prefer maintained native messaging integrations where possible and review protocol and client trust assumptions. ([original repository](https://github.com/pfn/keepasshttp))
- [Keebuntu](https://github.com/dlech/Keebuntu) - KeePass 2.x plugins for Linux desktop integration.
- [KeeAgent](https://github.com/dlech/KeeAgent) - KeePass 2.x plugin that lets other programs access SSH keys stored in a KeePass database.
- [KeePassRPC](https://github.com/kee-org/keepassrpc) - KeePass plugin used by the Kee browser add-on to connect browsers to KeePass.
- [AdvancedConnectPlugin](https://github.com/aalbng/AdvancedConnectPlugin) - KeePass plugin for configuring application-specific direct connections.
- [QuickConnectPlugin](https://github.com/cristianst85/QuickConnectPlugin) - KeePass plugin for connecting to Windows, Linux, and ESXi hosts.
- [KeePassNatMsg](https://github.com/smorks/keepassnatmsg) - Native Messaging integration for KeePass and compatible browser extensions.
- [KeePassRDP](https://github.com/iSnackyCracky/KeePassRDP) - Remote Desktop connection integration for KeePass entries.
- [KeeAutoExec](https://keepass.info/plugins.html#keeautoexec) - Official plugin for automatically opening additional databases.
- [KeePassCommander](https://github.com/MircoBabin/KeePassCommander) - Named-pipe integration for external applications and scripts.
- [AppIdLinker](https://github.com/zedseven/AppIdLinker) - Adds Android application IDs to entries to improve mobile entry matching.
- [KeeLocker](https://github.com/Gugli/KeeLocker) - BitLocker volume integration.
- [KeePassRest](https://www.smartftp.com/en-us/keepassrest) - REST interface for KeePass integration with SmartFTP.
- [KeeSAPLogon](https://sourceforge.net/projects/keesaplogon/) - SAP logon integration.
- [KeePassVeraCryptMount](https://github.com/F2NA50OC1/KeePassVeraCryptMount) - VeraCrypt volume mounting integration. ([alternative maintained fork](https://github.com/TheFreeman193/KeePassVeraCryptMount))
- [RDPPlugin](https://keepass.info/plugins.html#rdpplugin) - Remote Desktop Protocol integration.
- [OneTimeSecretShare](https://github.com/davidsiv/KeePass-OneTimeSecretShare) - Integrates with OneTime Secret for intentional sharing of selected secrets; review the service and its trust model.
- [KeePassOpenId](https://github.com/khelmar/KeePassOpenId) - Associates entries with OpenID provider accounts.
- [TeamViewerAndAmmyy](https://github.com/EmilKmetski/KeePassTeamViewerAndAmmy) - Remote support application integration.
- [Remote Desktop Manager Plugin](https://devolutions.net/integration-center/keepass/) - KeePass integration in Devolutions Remote Desktop Manager.
- [KPSAPLaunch](https://github.com/arteeecz/KeePass-plugins) - SAP GUI and Business Client integration. ([maintained fork](https://github.com/abgunes/SAPAutoLogon))
- [KeeDocker](https://github.com/moritonal/KeeDocker) - Plugin for launching Docker containers.
- [KeePass Web SSO](https://github.com/andrea-feichtmayr/keepass-web-sso) - URL scheme integration for single sign-on workflows.
- [KeePassRunAsPlugin](https://github.com/6cUbi57z/KeePassRunAsPlugin) - Legacy plugin for starting applications using selected credentials.
- [KeePassPinEntry](https://github.com/djherbis/keepass-pinentry) - Experimental GPG pinentry integration for KeePass.

### Import and Export Plugins

- [SIC2KeePass](https://github.com/Alezy80/SIC2KeePass) - KeePass plugin for importing SafeInCloud databases directly or from exported XML.
- [KeePassBrowserImporter](https://github.com/JanisEst/KeePassBrowserImporter) - Imports credentials from web browsers.
- [KeePassSubsetExport](https://github.com/lukeIam/KeePassSubsetExport) - Exports selected subsets of entries to separate databases.
- [SimpleSelectionExport](https://github.com/markjszy/SimpleSelectionExport) - Exports selected entries to a plain text file.
- [OneVault](https://github.com/juanii/OneVault) - Imports 1Password OPVault bundles.
- [OnePIF](https://github.com/juanii/OnePIF) - Imports 1Password Interchange Format files.
- [1P2KeePass](https://github.com/diimdeep/1P2KeePass) - Imports 1Password Interchange Format files.
- [CardFileKPPlugin](https://github.com/antboy/CardFileKPPlugin) - Imports Microsoft Cardfile files.
- [KeePassNewKeyExport](https://github.com/JanisEst/KeePassNewKeyExport) - Exports selected entries into a database with a different master key.
- [MSWifiPlugin](https://github.com/elgesl/keepass-mswifiimport) - Imports Windows wireless network profiles for backup.
- [KeePassPfpConverter](https://github.com/adrium/KeepassPfpConverter) - Imports and exports Pain-free Passwords backup files.
- [MSDN/TechNet Key Importer](https://github.com/svickn/microsoft-key-importer-plugin) - Imports Microsoft license key export XML files.
- [Vault3Importer](https://sourceforge.net/projects/kpvault3importer/) - Imports Vault3 XML data.
- [KdbxLite](https://keepass.info/plugins.html#kdbxlite) - Creates secondary KDBX files without entry attachments.
- [TheVaultExport](https://keepass.info/plugins.html#thevault) - Exports to The Vault CSV format.
- [KeeOldFormatExport](https://keepass.info/plugins.html#keeoldfmt) - Exports to older KeePass database formats.
- [CodeWallet 3 Import](https://keepass.info/plugins.html#cw3import) - Imports CodeWallet 3 text exports.
- [Seclave Plugin](https://github.com/seclave/seclave_keepassplugin) - Exports entries to Seclave password manager hardware.

### Themes and Icons

- [KeeTheme](https://github.com/xatupal/KeeTheme) - Custom themes for KeePass 2.
- [Yet Another Favicon Downloader](https://github.com/navossoc/KeePass-Yet-Another-Favicon-Downloader) - Downloads website favicons for KeePass entries.
- [ColoredPassword](https://github.com/Rookiestyle/ColoredPassword) - Color-coded password characters.
- [KeePass Custom Icon Dashboarder](https://github.com/incognito1234/KeePass-Custom-Icon-Dashboarder) - Downloads and manages custom entry icons.
- [ExeIconPicker](https://github.com/Eveldee/KeePass-ExeIconPicker) - Imports icons from executable files.
- [FluentPass](https://github.com/YoungSx/fluentpass) - Fluent Design interface plugin for KeePass 2.
- [FluentTheme](https://github.com/WestMc002/KeePass-Fluent-Theme) - Windows 11-inspired KeePass themes.
- [KeePassFaviconExtractor](https://github.com/zeynelozturk/KeepassFaviconExtractor) - Downloads website favicons for entries.
- [KeeFetch](https://github.com/tzii/KeeFetch) - Favicon downloader for KeePass 2.
- [KeePass Catppuccin](https://github.com/sebimohr/keepass-catppuccin) - Catppuccin color theme for KeePass 2.
- [Favicon Downloader](https://sourceforge.net/projects/keepass-favicon/) - Downloads icons for website entries.
- [DarkenKP](https://github.com/BradyThe/DarkenKP) - Dark color scheme for KeeTheme.
- [KeePass Modern Dark Theme](https://github.com/kulmi84/KeePass-Modern-Dark-Theme) - Dark KeeTheme styles and monochrome icons.
- [Pleasant KeePass Dark Mode](https://github.com/kulmi84/Pleasant-KeePass-Dark-Mode) - Dark theme for Pleasant KeePass.
- [KeePassFont](https://github.com/gh-andre/KeePassFont) - Adjusts KeePass interface fonts.

### KeeWeb Plugins

- [KeeWeb plugins](https://github.com/keeweb/keeweb-plugins) - Upstream KeeWeb plugin and translation repository.
- [KeeWeb Iconify](https://github.com/KeJunMao/keeweb-plugin-iconify) - Custom icons from Iconify for KeeWeb.

### Entry Management and Interface

- [KPEntryTemplates](https://github.com/mitchcapper/KPEntryTemplates) - Custom entry forms and templates.
- [KeePassQRCodeView](https://github.com/JanisEst/KeePassQRCodeView) - Displays entry fields as QR codes.
- [EarlyUpdateCheck](https://github.com/Rookiestyle/EarlyUpdateCheck) - Checks for KeePass and plugin updates before opening a database.
- [KPColorChange](https://github.com/Rookiestyle/KPColorChange) - Highlights expired and soon-to-expire entries.
- [KeePassTimestampChanger](https://github.com/JanisEst/KeePassTimestampChanger) - Edits entry timestamps; changes can affect synchronization.
- [KPEnhancedEntryView](https://sourceforge.net/projects/kpenhentryview/) - Enhanced entry details panel with editable fields.
- [KPFloatingPanel](https://github.com/mitchcapper/KPFloatingPanel) - Floating panel for quick access to KeePass entries.
- [PatternPass](https://github.com/zedseven/PatternPass) - Stores and displays pattern-based passwords.
- [KeePassTrayIconLockState](https://github.com/Aldaviva/KeePassTrayIconLockState) - Modern Windows tray icon reflecting database lock state.
- [TrayRecentFiles](https://github.com/fdbeirao/KeePassTrayRecentFiles) - Lists recently opened files in the system tray menu.
- [KeepLastEntry](https://github.com/ArtyoZ/KeepLastEntry) - Restores the last selected entry.
- [KeeUnicodeURL](https://github.com/ArtyoZ/KeeUnicodeURL) - Displays Unicode representations of internationalized domain names.
- [Title Display](https://github.com/apollo2k4/titledisplay) - Customizes the main window title.
- [KeePassCPEO](https://github.com/quinterojose/KeePassCPEO) - Adds custom options to the password expiration menu.
- [KPEnhancedListView](https://github.com/betonme/kpenhancedlistview) - Enhanced KeePass entry list with inline editing.
- [ReferenceCheck](https://github.com/Rookiestyle/ReferenceCheck) - Displays field references and warns about deleting referenced entries.
- [GroupColumn](https://github.com/jnash67/KeePassGroupColumn) - Adds a group column to the entry list.
- [ExtendSelection](https://github.com/georgoswonkos/ExtendSelectionPlugin) - Extends text selection to whole words.
- [KeeResize](https://keepass.info/extensions/v2/keeresize/) - Makes additional KeePass dialogs resizable.
- [NotesFontSelector](https://github.com/Rookiestyle/NotesFontSelector) - Customizes the entry notes font.
- [NotesSearch](https://besch-it.com/keepass-notes-search-plugin-innerhalb-der-kommentare-suchen-search-within-notes-field/) - Searches within entry notes.
- [KeeUIExt](https://keepass.info/plugins.html#keeuiext) - Official plugin extending KeePass interface customization.
- [EditEntryGroup](https://sourceforge.net/projects/editentrygroup/) - Adds a group selector to the entry editor.
- [KPSourceForgeUpdateChecker](https://sourceforge.net/projects/kpsfupdatechecker/) - Update-checking integration for KeePass plugins hosted on SourceForge.
- [KPFieldsAdminConsole](https://sourceforge.net/projects/kpfieldsadminconsole/) - Statistics and bulk editing of entry fields.
- [KeeModifiedBy](https://keepass.info/plugins.html#keemodifiedby) - Records the operating system account and computer that edited an entry.
- [On-Screen Keyboard 2](https://keepass.info/plugins.html#osk2) - Windows on-screen keyboard for the master password dialog.
- [QrCodeGenerator](https://keepass.info/plugins.html#qrcodegen) - Displays passwords as QR codes.
- [KeeSetPriority](https://github.com/jalorodri/KeeSetPriority) - Configures KeePass process priority.
- [Password Modified Column](https://github.com/andrew-schofield/keepass2-passwordmodifiedcolumn) - Adds a column for the password's last modification date.
- [KeePassGroupViews](https://github.com/BlackF1re/KeePassGroupViews) - Per-group column layouts.

## Tools

### Database Comparison and Merge

- [keepass-diff](https://github.com/Narigo/keepass-diff) - Command-line tool written in Rust for showing differences between two KeePass database files.
- [kp-diff](https://github.com/aivanovski/kp-diff) - Command-line tool written in Kotlin for showing differences between KeePass database files.
- [keepass-merge](https://github.com/louib/keepass-merge) - Command-line utility for merging KDBX databases.
- [KeePassDiff 2](https://github.com/tomlin7/keepassdiff2) - Desktop utility for comparing and merging KDBX databases. ([original version](https://github.com/tomlin7/KeePassDiff))
- [go-keepass-diff](https://github.com/hoelzro/go-keepass-diff) - Go utility for comparing KeePass databases.
- [keepassmerge (Java)](https://github.com/toby1984/keepassmerge) - Java library, command-line tool and web application for merging KDBX 3.1 and 4.0 databases.
- [KDBX Diff Analyzer](https://github.com/smolkapps/kdbx-diff) - Self-hosted web utility for comparing databases and transferring, importing or deduplicating entries; use only a trusted local instance.

### Backup and File Synchronization

- [keepass-print](https://github.com/mojoaxel/keepass-print) - JavaScript command-line tool for printing password lists for long-term backup; protect the plaintext output.
- [kdbx-vault-sync](https://github.com/manuel-koch/kdbx-vault-sync) - Synchronizes KeePassXC vaults across macOS hosts using rsync.
- [keepassxc-webdav-sync](https://github.com/mikap3/keepassxc-webdav-sync) - WebDAV synchronization integration for KeePassXC.
- [keepass-cloud-syncer](https://github.com/barfi/keepass-cloud-syncer) - PowerShell synchronization utility for KeePass.
- [keepass-bw-sync](https://github.com/crudobi/keepass-bw-sync) - Early-stage synchronization utility for KeePass and Bitwarden.
- [ns8-passbolt-export](https://github.com/tebbiworld/ns8-passbolt-export) - NethServer 8 module for encrypted Passbolt backups in KDBX 4.
- [keepassDrive](https://github.com/prygrn/keepassDrive) - Google Drive synchronization helper for KeePass databases.
- [Groceries](https://github.com/sultanuttarik/Groceries) - Windows GUI for scheduled KDBX backups and retention.
- [KeePassXC Cloud Sync](https://github.com/gamba69/KeePassXC-Cloud-Sync) - Windows utility for synchronizing encrypted KDBX files across cloud storage providers.

### Migration and Conversion

- [pass import](https://github.com/pass-extension/pass-import) - Extension for pass that imports KeePass and other password-manager data; its pimport utility also supports KDBX output.
- [KeePass2 to KeePassX Converter](https://github.com/dvorka/keepass2-to-keepassx) - Java tool for converting KeePass 2 databases to legacy KeePassX format.
- [enpass-to-keepass](https://github.com/jsphpl/enpass-to-keepass) - Tool for converting Enpass CSV exports for import into KeePass databases with KeePassXC.
- [Bitwarden to KeePass](https://github.com/davidnemec/bitwarden-to-keepass) - Migrates Bitwarden data to KDBX.
- [kp2bw](https://github.com/kjanat/kp2bw) - Migrates KeePass databases to Bitwarden or Vaultwarden.
- [pass-to-keepassxc](https://github.com/proprietary/pass-to-keepassxc) - Migration from pass password stores to KeePassXC.
- [enpass2keepassxc](https://github.com/nilsding/enpass2keepassxc) - Converts Enpass JSON exports to KeePassXC-compatible XML.
- [bcup2kdbx](https://github.com/dizitart/bcup2kdbx) - Converts Buttercup vaults to KDBX 4.
- [firefox2keepass](https://github.com/calebe94/firefox2keepass) - Converts Firefox login exports into KeePass-compatible CSV.
- [keyring-to-kdbx](https://github.com/McCio/keyring-to-kdbx) - Migrates system keyring credentials into KDBX.
- [keepass-to-bitwarden-validator](https://github.com/bnutz/keepass-to-bitwarden-validator) - Checks completeness of KeePass to Bitwarden or Vaultwarden migrations.
- [eWallet2KeePass](https://github.com/ormico/ewallet2keepass) - Converts eWallet exports to KeePass XML.
- [atk](https://github.com/graynk/atk) - Converts Aegis exports to KeePass-compatible data.
- [KeePass Converter](https://github.com/propan/keepass-converter) - Converts KeePass exports to CSV files.
- [CSV2XML](https://sourceforge.net/p/keepass/discussion/329220/thread/f7f9fd03/) - PowerShell converter for CSV files with extra fields and groups.
- [CSV2KDBX](https://sourceforge.net/p/keepass/discussion/329220/thread/f5d520fa26/) - PowerShell converter for CSV to KDBX.
- [Proton Pass JSON to CSV](https://sourceforge.net/p/keepass/discussion/329220/thread/5316cf53b3/) - Migration converter for Proton Pass JSON exports.
- [Password Boss JSON to CSV](https://sourceforge.net/p/keepass/feature-requests/2865/) - Migration converter for Password Boss JSON exports.
- [Sydatec Password Guard to CSV](https://sourceforge.net/p/keepass/discussion/329221/thread/56dd1d8e3d/) - Migration converter for Password Guard exports.
- [KeePass XML to CSV](https://sourceforge.net/p/keepass/discussion/329220/thread/1c37d4367c/) - PowerShell converter for KeePass XML exports.
- [KeePass CSV export stylesheet](https://www.yaroc.ch/__contribs__/KeePass_csv_export_xsl/) - Configurable XSL stylesheet for KeePass CSV export.
- [Bitwarden to KeePass (k3karthic)](https://github.com/k3karthic/bitwarden-to-keepass) - Converts Bitwarden exports to KeePass databases.
- [Buttercup Importer](https://github.com/buttercup/buttercup-importer) - Library for importing KeePass XML exports into Buttercup; direct KDBX import was removed in version 3.
- [lastpass2keepass](https://github.com/anirudhjoshi/lastpass2keepass) - Legacy utility for converting LastPass exports to KeePass XML.
- [enpasstokeepass](https://github.com/joergschultzelutter/enpasstokeepass) - Imports Enpass JSON exports and attachments into KeePass.
- [bitwarden-exporter](https://github.com/arpanrec/bitwarden-exporter) - Bitwarden to KeePass export utility.
- [last2kdbx](https://github.com/imyelo/last2kdbx) - Converts LastPass CSV exports to KDBX.
- [enpassjson2keepasscsv](https://github.com/ahilwers/enpassjson2keepasscsv) - Converts Enpass JSON exports into KeePass-compatible CSV.
- [kp21p](https://github.com/niksamokhvalov/kp21p) - Migration utility for moving from KeePass to 1Password.
- [merge-csv-keepass](https://github.com/skorotkiewicz/merge-csv-keepass) - Merges CSV exports and removes duplicates.
- [pass2csv](https://github.com/calebe94/pass2csv) - Converts pass password-store data into KeePass-compatible CSV.
- [e2kp](https://github.com/haroon/e2kp) - Converts eWallet data into KeePass format.
- [FirefoxPasswordCsv4KeePass](https://github.com/Chronona/FirefoxPasswordCsv4KeePass) - Reformats Firefox CSV exports for KeePass.
- [mrpassword2keepass](https://github.com/nblock/mrpassword2keepass) - Migration from MrPassword to KDBX.
- [keepass-vault-migrator](https://github.com/hb3nce04/keepass-vault-migrator) - Migration utility for moving from KeePass to HashiCorp Vault.
- [sic2kp](https://github.com/nom0x0nk/sic2kp) - Migration from SafeInCloud to KeePass with custom-field support.
- [aegis-keepass](https://github.com/wsj-br/aegis-keepass) - Local web utility for importing Aegis OTP data into KDBX.
- [bwkp](https://github.com/Neur0toxine/bwkp) - Bidirectional Bitwarden and KeePassXC migration utility.
- [Antares](https://github.com/be-ys-cloud/Antares) - Imports and exports secrets between KeePass and HashiCorp Vault.
- [bw2kpxc](https://github.com/iamgreggarcia/bw2kpxc) - Converts Bitwarden JSON exports to KeePassXC-compatible CSV.
- [migrateKasperskyPasswordManagerToKeePassXC](https://github.com/mikejkelley/migrateKasperskyPasswordManagerToKeePassXC) - Converts Kaspersky Password Manager text exports to CSV for KeePassXC.
- [kwallet-password-import](https://github.com/Tojori/kwallet-password-import) - Imports KeePassXC CSV exports into KDE Wallet.
- [buttercup-to-keepassxc](https://github.com/kevinoliveira/buttercup-to-keepassxc) - Converts Buttercup exports to KeePassXC-compatible CSV.
- [KPM2CSV](https://github.com/Th3Shadowbroker/KPM2CSV) - Converts Kaspersky Password Manager exports into CSV.
- [KeePassToKaspersky](https://github.com/hyuse98/KeePassToKaspersky) - Converts KeePassXC CSV exports to the Kaspersky Password Manager format.
- [CodeWallet 6 Konverter](https://keepass.info/plugins.html#cw6tocsv) - Converts CodeWallet 6 exports with support for group mapping.
- [eWallet Data Liberator](https://keepass.info/plugins.html#ewalletdatalib) - Migration utility for eWallet data.

### Launchers and Desktop Integration

- [ulauncher-keepassxc](https://github.com/pbkhrv/ulauncher-keepassxc) - Ulauncher extension for quickly searching a KeePassXC database.
- [Alfred KeePassXC Workflow](https://github.com/lxbrvr/alfred-keepassxc-workflow) - Alfred workflow for accessing KeePassXC entries.
- [keepassxc-fzf](https://github.com/creusvictor/keepassxc-fzf) - Interactive terminal search for KeePassXC entries using fzf.
- [keepassxc-dmenu](https://github.com/natrys/keepassxc-dmenu) - Dmenu-based KeePassXC entry selection and Auto-Type.
- [Vicinae KeePassXC](https://github.com/sagebind/vicinae-keepassxc) - Vicinae integration for KeePassXC Auto-Type.
- [StreamDeck KeePass](https://github.com/VictorGrycuk/StreamDeck-KeePass) - Stream Deck integration for KeePass databases.
- [KPLauncher](https://keepass.info/plugins.html#kplauncher) - Official utility for launching KeePass using a selected CPU architecture.
- [KRunner KeePassXC](https://github.com/naglfar/krunner-keepassxc) - KRunner integration for KeePassXC using Secret Service.
- [KPass](https://github.com/Angoll/KPass) - Alfred workflow integrating with KeePassXC.
- [rofi-keepass](https://github.com/M3NIX/rofi-keepass) - Rofi frontend for KeePass.
- [alfred-keepass-workflow](https://github.com/ifooth/alfred-keepass-workflow) - Alfred workflow for KeePass.
- [KP Manager](https://github.com/fmartineze/kpmanager) - Launcher for multiple KeePassXC databases.
- [OmaKeePick](https://github.com/mirecad/omakeepick) - Read-only KeePass picker for Omarchy.
- [SuperCmd KeePass](https://github.com/joaogsleite/supercmd-keepass) - Experimental read-only KDBX viewer for SuperCmd and Raycast.
- [uTools KeePassXC](https://github.com/trentlee0/utools-keepassxc) - uTools launcher integration using KeePassXC CLI.
- [sesam](https://github.com/john-athan/sesam) - macOS search interface for KeePassXC, 1Password and Keychain.

### Credential Integration and Automation

- [git-credential-keepassxc](https://github.com/Frederick888/git-credential-keepassxc) - Git credential helper that uses KeePassXC as a credential store.
- [keepass-2-file](https://github.com/Dracks/keepass-2-file) - Command-line tool for generating plaintext config files from secrets stored in a KeePass database.
- [secrets-dispatcher](https://github.com/nikicat/secrets-dispatcher) - Secret Service proxy that adds per-application approval and an audit log in front of any Secret Service keyring, including KeePassXC's, showing which apps read stored entries.
- [Ansible KeePass Lookup](https://github.com/viczem/ansible-keepass) - Ansible lookup plugin for KeePass database entries.
- [KeePassXC Cryptomator](https://github.com/purejava/keepassxc-cryptomator) - Cryptomator integration for storing vault passwords in KeePassXC.
- [KeePassXC Proxy Rust](https://github.com/varjolintu/keepassxc-proxy-rust) - Native Messaging proxy for KeePassXC browser integrations.
- [keepassxc-proxy-client](https://github.com/hargoniX/keepassxc-proxy-client) - Command-line client for KeePassXC proxy integration.
- [kpxcpc](https://github.com/nwwdles/kpxcpc) - Command-line client for the KeePassXC proxy.
- [keepassxc-cli (biometric wrapper)](https://github.com/mietzen/keepassxc-cli) - KeePassXC command-line wrapper with biometric unlocking.
- [KeePassXC Mail](https://github.com/kkapsner/keepassxc-mail) - MailExtension integration with KeePassXC.
- [keepassxc-ssh-agent](https://github.com/mietzen/keepassxc-ssh-agent) - macOS SSH agent proxy with Touch ID integration.
- [keypaste](https://github.com/notinferred/keypaste) - Local KDBX-based secrets manager with configurable approval rules.
- [PowerPass](https://github.com/chopinrlz/powerpass) - PowerShell secrets management with KeePass 2 integration on Windows.
- [keepass-auth-source](https://github.com/fishbacon/keepass-auth-source) - Emacs auth-source integration for KeePass.
- [vault-keepassxc-client](https://github.com/hansmi/vault-keepassxc-client) - Retrieves Ansible Vault passwords through KeePassXC integration.
- [keeenv](https://github.com/scross01/keeenv) - Populates application environment variables from a KeePass database.
- [desktop-secrets](https://github.com/it-atelier-gn/desktop-secrets) - Local secrets integration for application configuration and subprocess environments.
- [keepass-env](https://github.com/tandav/keepass-env) - Loads configuration values from KDBX databases.
- [ansible-keepass](https://github.com/Nekmo/ansible-keepass) - Ansible privilege escalation integration for KeePass.
- [KeePass URL Overrides](https://github.com/kvaps/keepass-url-overrides) - Collection of KeePass 2 URL override scripts.
- [salakala](https://github.com/auth70/salakala) - Application configuration utility with KeePass and other secret providers.
- [SecretManagement.KeePass](https://github.com/JustinGrote/SecretManagement.KeePass) - Proof-of-concept KeePass extension for PowerShell SecretManagement.
- [keepass-gradle-plugin](https://github.com/Anvell/keepass-gradle-plugin) - Gradle integration for KeePass-backed project configuration.
- [Black-Cockpit KeePass collection](https://github.com/Black-Cockpit/keepass) - Ansible collection for managing secrets in KeePass databases.
- [parnas](https://github.com/sndl/parnas) - Configuration parameter storage utility with a KeePass backend.
- [Tabby KeePass SSH](https://github.com/search5/tabby-ssh-keepass) - Tabby plugin for KeePass-backed SSH authentication.
- [keessh-nogui](https://github.com/gavinwy/keessh-nogui) - Headless SSH agent using KDBX 4 databases.
- [switchenv](https://github.com/christiaanwesterbeek/switchenv) - Switches application environment files using KeePass entries.
- [keepassxc-wsl](https://github.com/is-blackhole/keepassxc-wsl) - Accesses KeePassXC running on Windows from WSL using its browser integration.
- [KeePass for SiYuan](https://github.com/Zuoqiu-Yingyi/siyuan-plugin-keepass) - SiYuan plugin; repository is a read-only subtree of the upstream monorepo.

### Scripting and Developer Tools

- [KPScript](https://keepass.info/help/v2_dev/scr_sc_index.html) - Official KeePass scripting utility.
- [PoShKeePass](https://github.com/PSKeePass/PoShKeePass) - PowerShell module for KeePass.
- [PlgxExtractor](https://github.com/Geograph-us/PlgxExtractor) - Utility for unpacking KeePass plugin packages.
- [KeePass Plugin Boilerplate](https://github.com/zedseven/KeePass-Plugin-Boilerplate) - Starter project for KeePass plugin development.
- [KeePassPluginDevTools](https://github.com/dlech/KeePassPluginDevTools) - Helpers for unit testing KeePass plugins.
- [PlgxUnpacker.Tools](https://github.com/cristianst85/PlgxUnpacker.Tools) - Tools for unpacking KeePass plugin packages.
- [KeePassPluginVifHelper](https://github.com/zedseven/KeePassPluginVifHelper) - Creates and signs plugin version information files.
- [PowerShellKeePass](https://github.com/My-Random-Thoughts/PowerShellKeePass) - PowerShell 5 module for KeePass database management.
- [KeePosh](https://github.com/MikeShepard/KeePosh) - PowerShell module for KeePass.
- [kdbxParser](https://github.com/d-Rickyy-b/kdbxParser) - Command-line viewer for KDBX metadata.
- [KeePassImportExport](https://github.com/thordreier/KeePassImportExport) - PowerShell entry import and export wrappers.
- [SimpleKeePass](https://github.com/TomasBouda/SimpleKeePass) - PowerShell module for KeePass databases.
- [KeepassPowershell](https://github.com/hummigbird1/KeepassPowershell) - PowerShell cmdlets for KeePass databases.

### Packaging and Deployment

- [KeeWeb on YunoHost](https://github.com/YunoHost-Apps/keeweb_ynh) - YunoHost package for KeeWeb.
- [KeePassXC Flathub](https://github.com/flathub/org.keepassxc.KeePassXC) - Flatpak packaging for KeePassXC.
- [Docker KeePassXC](https://github.com/linuxserver/docker-keepassxc) - Container image with a browser-accessible KeePassXC desktop.
- [keepass4web-rs](https://github.com/lixmal/keepass4web-rs) - Rust web server for accessing KeePass databases; review deployment trust before use.

### Other Utilities

- [KeePass Icons](https://github.com/Rhodney/keepass-icons) - Icon collection for KeePass entries.
- [medic](https://github.com/sts10/medic) - Password health checker for KeePass databases.
- [ykDroid](https://github.com/pp3345/ykDroid) - Android YubiKey challenge-response USB and NFC driver.
- [K2AUSBKeyboard](https://github.com/whs/K2AUSBKeyboard) - USB keyboard plugin for Keepass2Android.
- [keep-in-touch](https://github.com/louib/keep-in-touch) - Contact manager based on encrypted KDBX 4 databases.
- [KdbxPad](https://github.com/koy77/kdbxpad) - Password-protected text editor using standard KDBX containers.
- [KeePass Fidelity](https://github.com/helcel-net/keepass-fidelity) - Android loyalty card manager with standalone KDBX storage or Keepass2Android integration.
- [PassUp](https://github.com/1uckyPh4nt0m/PassUp) - Password update utility supporting KeePass-compatible vaults.
- [andcli](https://github.com/tjblackheart/andcli) - Terminal 2FA authenticator supporting KDBX vaults.
- [KeeLink](https://github.com/andreacioni/KeeLink) - Keepass2Android QR-based integration with an optional self-hosted web service.
- [HIBPBloomFilter](https://github.com/mihaifm/HIBPBloomFilter) - Prebuilt Bloom-filter data for the HIBP Offline Check plugin.
- [keepassxcfilter](https://github.com/johndoe31415/keepassxcfilter) - Filters KeePassXC database entries by tags.

## Security

- [mod0keecrack](https://github.com/devio/mod0keecrack) - KeePass 2 database master-password cracker.
- [John the Ripper keepass2john](https://github.com/openwall/john/blob/bleeding-jumbo/src/keepass2john.c) - Tool for extracting KeePass database hashes for John the Ripper and Hashcat.
- [KeeFarce](https://github.com/denandz/KeeFarce) - Tool for extracting passwords from KeePass 2.x databases directly from memory.
- [KeeThief](https://github.com/GhostPack/KeeThief) - Tool for extracting KeePass 2.x key material from memory and enumerating KeePass trigger-system behavior.
- [KeePassHax](https://github.com/HoLLy-HaCKeR/KeePassHax) - Historical security research project concerning KeePass process memory exposure.

## Docs and Articles

- [KeePass Help Center](https://keepass.info/help/base/index.html) - Official KeePass documentation and tutorials.
- [KeePass Edition Comparison](https://keepass.info/compare.html) - Official feature and format comparison of KeePass 1.x and 2.x.
- [KDBX 4](https://keepass.info/help/kb/kdbx_4.html) - Official documentation for the KDBX 4 file format.
- [Reverse Engineered KeePass (KDBX 3) File Format](./doc/kdbx_format.html) - Reverse-engineered documentation for the KDBX 3 file format.
- [Reading a KeePass 2 file with Go](https://www.sysorchestra.com/reading-a-keepass-file-from-go/) - Historical article about parsing KeePass 2 database files with Go. ([local notes](./doc/reading-keepass-2-with-go.md))
- [KeePass file format explained](https://gist.github.com/lgg/e6ccc6e212d18dd2ecd8a8c116fb1e45) - Notes explaining the KeePass database file format.
- [KeePass v2.x (KDBX v3.x) file format](https://gist.github.com/msmuenchen/9318327) - Notes about the KeePass v2.x KDBX v3.x file format.
- [KeePassXC Specs](https://github.com/keepassxreboot/keepassxc-specs) - Schema and documentation for KeePassXC database handling.
- [KeePassJava2 Format Notes](https://github.com/jorabin/KeePassJava2#keepassjava2-and-keepass) - Schema and diagram for KeePassJava2 database handling.
- [KDBX V4 format](https://palant.info/2023/03/29/documenting-keepass-kdbx4-file-format/) - Detailed article documenting the KeePass KDBX 4 file format.
- [How difficult to crack KeePass master password?](https://security.stackexchange.com/questions/8476/how-difficult-to-crack-keepass-master-password) - Discussion of KeePass master password brute-force resistance.
- [KeePass Plugins and Extensions](https://keepass.info/plugins.html) - Official directory of KeePass extensions.
- [CVE-2023-32784](https://nvd.nist.gov/vuln/detail/CVE-2023-32784) - Security advisory for a memory disclosure issue affecting KeePass before 2.54.
- [KDBX Compendium](https://sseemayer.github.io/kdbx-compendium/1-introduction/index.html) - Developer documentation and interoperability notes for KDBX.
- [Plugin Integrity](https://keepass.info/integrity_etc.html) - Official checksums and signatures for KeePass extensions.
- [KeePass Plugin Installation and Security](https://keepass.info/help/v2/plugins.html) - Official instructions for installing plugins and assessing their trust requirements.
- [KeePass_plugins](https://github.com/CennoxX/KeePass_plugins) - Structured metadata and links for plugins listed in the official catalog.
- [KeePass import and export formats](https://keepass.info/help/base/importexport.html) - Official documentation of supported migration and interchange formats.
- [KeePass generic CSV importer](https://keepass.info/help/kb/imp_csv.html) - Official documentation for importing CSV data.
- [KeePass Enhanced Security Configuration](https://github.com/onSec-fr/Keepass-Enhanced-Security-Configuration) - Community guide to KeePass security settings; assess advice against the official documentation.
- [KeePass and KeeAgent Setup](https://github.com/mendhak/keepass-and-keeagent-setup) - Guide to KeeAgent and SSH key management.
- [KeePass plugins by Dirk Heitzmann](https://github.com/dirkheitzmann/keepass-plugins) - Author-maintained overview and version information for KeePass plugins.
- [KeePass Chinese Translation](https://github.com/LightAPIs/KeePass-cn) - Simplified Chinese language resources for KeePass.
- [KDBX from scratch](https://github.com/bongani-m/kdbx-from-scratch) - Educational Rust KDBX parser and accompanying articles.
- [German passphrase word lists](https://github.com/diplomendstadium/wortlisten) - German word lists for KeePassXC passphrase generation.
- [Awesome KeeWeb](https://github.com/emamut/awesome-keeweb) - Additional curated list of KeeWeb plugins and themes.

### Docs and Articles RU

- [Настраиваем URL Overrides в Keepass2](https://habr.com/ru/articles/303894/) - Guide to KeePass 2 URL Overrides for SSH, RDP, VNC, and other connections.
- [Пример базы Keepass для сетевого администратора](https://habr.com/ru/articles/304680/) - Practical KeePass database structure and automation examples for network administrators.
