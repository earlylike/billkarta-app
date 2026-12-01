import java.util.Properties

plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// Release signing: create keystore.properties next to this project (see PLAY_STORE_GUIDE.md).
val keystoreProps = Properties().apply {
    val f = rootProject.file("keystore.properties")
    if (f.exists()) f.inputStream().use { load(it) }
}

android {
    namespace = "com.earlylike.billkarta"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.earlylike.billkarta"
        minSdk = 29
        targetSdk = 36
        versionCode = 7
        versionName = "1.6"
    }

    signingConfigs {
        if (keystoreProps.containsKey("storeFile")) {
            create("release") {
                storeFile = rootProject.file(keystoreProps.getProperty("storeFile"))
                storePassword = keystoreProps.getProperty("storePassword")
                keyAlias = keystoreProps.getProperty("keyAlias")
                keyPassword = keystoreProps.getProperty("keyPassword")
            }
        }
    }

    buildTypes {
        debug {
            // Test build installs NEXT TO the Play Store app (different package + name, separate data)
            applicationIdSuffix = ".test"
            versionNameSuffix = "-test"
            resValue("string", "shortcut_pkg", "com.earlylike.billkarta.test")
        }
        release {
            resValue("string", "shortcut_pkg", "com.earlylike.billkarta")
            isMinifyEnabled = false
            if (keystoreProps.containsKey("storeFile")) {
                signingConfig = signingConfigs.getByName("release")
            }
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.activity:activity-ktx:1.9.3")
    implementation("androidx.webkit:webkit:1.12.1")
    implementation("com.google.android.play:app-update:2.1.0")
}
