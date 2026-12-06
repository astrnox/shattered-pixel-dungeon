/*
 * Shattered Pixel Dungeon - Chinese Edition fork
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 */

package com.shatteredpixel.shatteredpixeldungeon.utils;

import com.shatteredpixel.shatteredpixeldungeon.Dungeon;
import com.shatteredpixel.shatteredpixeldungeon.Statistics;
import com.shatteredpixel.shatteredpixeldungeon.messages.Messages;

import java.text.NumberFormat;
import java.util.Locale;

/**
 * Generates a compact, copy-pasteable summary of a daily run.
 * Kept as pure logic so it can be called from any UI (or a future button)
 * without touching layout code. Text is localized via the standard bundles.
 */
public class DailyShare {

	private DailyShare() {}

	/**
	 * Returns a multi-line share text for the current daily run, or null if
	 * the current game is not a daily run.
	 */
	public static String buildText() {
		if (Dungeon.hero == null || !Dungeon.daily) return null;

		NumberFormat num = NumberFormat.getInstance(Locale.CHINA);

		StringBuilder sb = new StringBuilder();
		sb.append(Messages.get(DailyShare.class, "title")).append('\n');
		sb.append(Messages.get(DailyShare.class, "hero"))
		  .append(Dungeon.hero.heroClass.title()).append('\n');
		sb.append(Messages.get(DailyShare.class, "seed"))
		  .append(Dungeon.customSeedText).append('\n');

		if (Statistics.highestAscent > 0) {
			sb.append(Messages.get(DailyShare.class, "ascent"))
			  .append(num.format(Statistics.highestAscent)).append('\n');
		} else {
			sb.append(Messages.get(DailyShare.class, "depth"))
			  .append(num.format(Statistics.deepestFloor)).append('\n');
		}
		sb.append(Messages.get(DailyShare.class, "score"))
		  .append(num.format(Statistics.totalScore)).append('\n');
		sb.append(Messages.get(DailyShare.class, "enemies"))
		  .append(num.format(Statistics.enemiesSlain)).append('\n');
		sb.append(Messages.get(DailyShare.class, "duration"))
		  .append(num.format((int) Statistics.duration)).append('\n');

		if (Dungeon.dailyReplay) {
			sb.append(Messages.get(DailyShare.class, "replay"));
		}
		return sb.toString();
	}
}
