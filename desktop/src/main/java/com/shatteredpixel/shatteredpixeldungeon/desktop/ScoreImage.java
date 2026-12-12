/*
 * Shattered Pixel Dungeon - Chinese Edition fork
 * GPLv3 - see LICENSE
 */

package com.shatteredpixel.shatteredpixeldungeon.desktop;

import javax.imageio.ImageIO;
import java.awt.Color;
import java.awt.Font;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.io.File;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

/**
 * Generates a pixel-styled daily result card as PNG (desktop only).
 * Called reflectively from core so the core module stays platform-neutral.
 */
public class ScoreImage {

	private ScoreImage() {}

	/**
	 * @param lines preformatted result lines (title first)
	 * @param outputDir directory to save the PNG into
	 * @return absolute path of the saved image, or null on failure
	 */
	public static String save(String[] lines, String outputDir) {
		try {
			int w = 480, h = 120 + lines.length * 34;
			BufferedImage img = new BufferedImage(w, h, BufferedImage.TYPE_INT_RGB);
			Graphics2D g = img.createGraphics();
			g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_OFF);
			g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_OFF);

			// dark parchment-like background with pixel border
			g.setColor(new Color(0x1a1410));
			g.fillRect(0, 0, w, h);
			g.setColor(new Color(0x8a6f43));
			g.fillRect(8, 8, w - 16, h - 16);
			g.setColor(new Color(0x2a2018));
			g.fillRect(12, 12, w - 24, h - 24);

			Font titleFont = new Font(Font.MONOSPACED, Font.BOLD, 22);
			Font bodyFont = new Font(Font.MONOSPACED, Font.PLAIN, 17);
			int y = 52;
			for (int i = 0; i < lines.length; i++) {
				String line = lines[i];
				if (line == null || line.isEmpty()) { y += 18; continue; }
				g.setFont(i == 0 ? titleFont : bodyFont);
				g.setColor(i == 0 ? new Color(0xffd77b) : new Color(0xe8dcc0));
				g.drawString(line, 28, y);
				y += 34;
			}
			g.dispose();

			File dir = new File(outputDir);
			if (!dir.exists()) dir.mkdirs();
			String stamp = new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.ROOT).format(new Date());
			File out = new File(dir, "daily-" + stamp + ".png");
			ImageIO.write(img, "png", out);
			return out.getAbsolutePath();
		} catch (Throwable t) {
			return null;
		}
	}
}
