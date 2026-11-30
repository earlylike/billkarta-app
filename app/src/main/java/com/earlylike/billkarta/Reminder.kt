package com.earlylike.billkarta

import android.app.AlarmManager
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import androidx.core.app.NotificationCompat
import java.util.Calendar

/** Daily "save your duty" reminder. Everything stays on the phone: a local alarm and a local notification. */
object Reminder {
    private const val PREFS = "bk_reminder"
    private const val CHANNEL = "duty_reminder"
    private const val NOTIF_ID = 4101
    private const val REQ = 4102

    private fun prefs(c: Context) = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE)

    fun configure(c: Context, on: Boolean, hour: Int, minute: Int, title: String, body: String) {
        prefs(c).edit().putBoolean("on", on).putInt("h", hour).putInt("m", minute)
            .putString("title", title).putString("body", body).apply()
        if (on) schedule(c) else cancel(c)
    }

    fun notificationsEnabled(c: Context) =
        (c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager).areNotificationsEnabled()

    /** Shows the reminder right now (used by the Test button). */
    fun test(c: Context, title: String, body: String) {
        prefs(c).edit().putString("title", title).putString("body", body).apply()
        show(c)
    }

    fun isOn(c: Context) = prefs(c).getBoolean("on", false)

    private fun pending(c: Context): PendingIntent =
        PendingIntent.getBroadcast(
            c, REQ, Intent(c, ReminderReceiver::class.java),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

    fun schedule(c: Context) {
        val p = prefs(c)
        if (!p.getBoolean("on", false)) return
        val cal = Calendar.getInstance().apply {
            set(Calendar.HOUR_OF_DAY, p.getInt("h", 20)); set(Calendar.MINUTE, p.getInt("m", 0))
            set(Calendar.SECOND, 0); set(Calendar.MILLISECOND, 0)
            if (timeInMillis <= System.currentTimeMillis() + 1000) add(Calendar.DAY_OF_YEAR, 1)
        }
        val am = c.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, cal.timeInMillis, pending(c))
    }

    fun cancel(c: Context) {
        (c.getSystemService(Context.ALARM_SERVICE) as AlarmManager).cancel(pending(c))
    }

    fun show(c: Context) {
        val p = prefs(c)
        val nm = c.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        nm.createNotificationChannel(
            NotificationChannel(CHANNEL, "Duty reminder", NotificationManager.IMPORTANCE_DEFAULT)
        )
        val open = PendingIntent.getActivity(
            c, 0, Intent(c, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )
        val n = NotificationCompat.Builder(c, CHANNEL)
            .setSmallIcon(R.drawable.ic_notif)
            .setContentTitle(p.getString("title", "Save today's duty"))
            .setContentText(p.getString("body", "Add today's duty in BillKarta."))
            .setContentIntent(open)
            .setAutoCancel(true)
            .setPriority(NotificationCompat.PRIORITY_DEFAULT)
            .build()
        try { nm.notify(NOTIF_ID, n) } catch (e: SecurityException) { /* notifications not allowed */ }
    }
}

class ReminderReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        Reminder.show(context)
        Reminder.schedule(context) // next day
    }
}

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) { Reminder.schedule(context) }
}
