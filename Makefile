DESTDIR    ?=
SYSCONFDIR ?= /etc

.PHONY: all install
all:

install:
	install -D -m 0755 fritz.initd $(DESTDIR)$(SYSCONFDIR)/init.d/fritz
	install -D -m 0644 example.py  $(DESTDIR)$(SYSCONFDIR)/fritz/fritz.py
