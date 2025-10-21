# -*- coding: utf-8 -*-

class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


# ==== Refactored Section Starts ====

# Define constants instead of using magic numbers and strings
MAX_QUALITY = 50
MIN_QUALITY = 0

AGED_BRIE = "Aged Brie"
BACKSTAGE = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"


class GildedRose:
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            # Legendary item "Sulfuras" does not change
            if item.name == SULFURAS:
                continue

            # Each type of item has its own update rule
            if item.name == AGED_BRIE:
                self._update_aged_brie(item)
            elif item.name == BACKSTAGE:
                self._update_backstage(item)
            else:
                self._update_normal_item(item)

    # --- Update rules for different item types ---
    def _update_normal_item(self, item):
        """Normal items decrease in quality every day,
        and twice as fast after the sell-by date."""
        self._decrease_quality(item)
        item.sell_in -= 1
        if item.sell_in < 0:
            self._decrease_quality(item)

    def _update_aged_brie(self, item):
        """Aged Brie increases in quality as it gets older."""
        self._increase_quality(item)
        item.sell_in -= 1
        if item.sell_in < 0:
            self._increase_quality(item)

    def _update_backstage(self, item):
        """Backstage passes increase in quality as the concert approaches,
        but drop to zero after the concert."""
        self._increase_quality(item)
        if item.sell_in < 11:
            self._increase_quality(item)
        if item.sell_in < 6:
            self._increase_quality(item)
        item.sell_in -= 1
        if item.sell_in < 0:
            item.quality = 0

    # --- Helper functions for adjusting quality ---
    def _increase_quality(self, item):
        """Increase item quality by one, without exceeding the max limit."""
        if item.quality < MAX_QUALITY:
            item.quality += 1

    def _decrease_quality(self, item):
        """Decrease item quality by one, without dropping below zero."""
        if item.quality > MIN_QUALITY:
            item.quality -= 1