"""Two-step verification page. Keep in step with libs/platform/auth (mfa_*.go)
and libs/platform-ui/src/auth in the depotex repo. The same page is in the
other products' guides (depotex/, wiki/ and planner/ _build/content_twostep.py):
change all three."""
from engine import H, P, UL, OL, TABLE, NOTE, WARN, STEPS, CODE, SHOT

PRODUCT = "Agile Planner"

TWO_STEP = [
    ("two-step-verification", dict(
        label="Two-step verification", title="Two-Step Verification", icon="shield",
        desc="Sign in with your password and a 6-digit code from an authenticator app; recovery codes, requiring it for administrators or everyone, and resetting it for someone who lost their phone",
        keywords=["two-step verification", "two-factor", "2fa", "mfa", "multi-factor", "authenticator", "authenticator app", "totp", "one-time code", "6-digit code",
                  "google authenticator", "microsoft authenticator", "authy", "1password", "recovery codes", "backup codes", "lost phone", "require", "grace period", "reset", "reset-mfa"],
        blocks=[
            H("Overview"),
            P(f"With two-step verification, signing in to {PRODUCT} with your password also asks for a 6-digit code from an authenticator app on your phone. Someone who learns your password still can't sign in. It is available on every license tier, and anyone can turn it on for their own account; administrators can require it."),
            TABLE(["You want to", "Go to"], [
                ["Turn it on for your own account", "[Set it up](#set-it-up)"],
                ["Sign in without your phone", "[Recovery codes](#recovery-codes)"],
                ["Require it for administrators or everyone", "[Require it](#require-it)"],
                ["Help someone who lost their phone and their codes", "[Reset it for someone](#reset-it-for-someone)"],
            ]),
            UL([
                "**Any authenticator app works**: Google Authenticator, Microsoft Authenticator, 1Password, Authy, Bitwarden and others that make time-based codes (TOTP). Nothing is sent to your phone, so it works without a signal.",
                "**Single sign-on is not asked for a code here.** People who sign in through your identity provider take their second step there.",
                "**API tokens are unchanged.** Command-line tools and build servers keep using their tokens; a code is asked only where a person types a password.",
            ]),

            H("Set it up"),
            STEPS([
                "Open your profile settings|Choose your picture at the top right, then **Security**. Under **Two-step verification** choose **Set up authenticator app** and enter your password.",
                "Scan the QR code|In your authenticator app add an account and scan the code. If you can't scan it, type the key shown beside it into the app.",
                "Enter the 6-digit code the app shows|Choose **Turn on**. Nothing changes at sign-in until this code is accepted.",
                "Save your recovery codes|Ten codes are shown once. Copy, download or print them and keep them away from your phone, then choose **I saved them**.",
            ]),
            P("In the app the entry is named **Planner** with your email address, or the app name your administrators set under **Settings → Appearance**. Which icon the app shows is the app's own choice: most pick one from the name, or show a letter."),
            SHOT("two-step-setup.png", "Setting up an authenticator app: the QR code, the key to type by hand, and the first code"),
            P("Your other sessions are signed out when you turn it on, and you get an email saying it was turned on. From then on, after your password, the sign-in page asks for the code."),
            SHOT("login-two-step.png", "The second step of signing in: the 6-digit code, or a recovery code instead"),
            NOTE("A sign-in waits five minutes for its code. Five wrong codes end it and you start again with your password; wrong codes also count toward the account lockout, like wrong passwords."),

            H("Recovery codes"),
            P("Each recovery code signs you in once when you can't use your app: on the code step choose **Use a recovery code**. You get an email each time one is used."),
            SHOT("two-step-recovery-codes.png", "The ten recovery codes, shown once, with Copy, Download and Print"),
            UL([
                "Your profile's **Security** section shows how many are left, and warns when two or fewer remain.",
                "**Make new recovery codes** replaces the whole set; the old codes stop working. It asks for your password.",
                "**Turn off** removes the second step and the codes. It asks for your password, and isn't offered while your administrators require two-step verification.",
            ]),
            SHOT("profile-two-step-card.png", "Two-step verification in the profile settings once it is on"),
            WARN("Resetting your password by email does not remove two-step verification. If you lose both your phone and your recovery codes, ask an administrator to [reset it](#reset-it-for-someone)."),

            H("Require it"),
            P("Under **Settings → Security → Two-step verification**, people with the `settings:write` permission choose who must use it:"),
            TABLE(["Level", "Who must set it up"], [
                ["**Optional** (default)", "Nobody; each person decides"],
                ["**Administrators**", "Everyone who can open Settings"],
                ["**Everyone**", "Every person who signs in with a password"],
            ]),
            SHOT("settings-security-two-step.png", "Settings → Security → Two-step verification, with the number of people the change reaches"),
            UL([
                "**Days to set it up** (0 to 30, 7 by default) is the grace period. Until it ends people see a reminder; after it they can't do anything else until they have set it up, on sessions that are already open too. With 0 days that happens at once, and may include you.",
                "New accounts get the same number of days from the day they are created.",
                "The page says how many people haven't set it up yet before you save, and afterwards how many still haven't.",
                "Accounts that only use single sign-on are never counted or asked.",
            ]),
            P("**Settings → Users** shows a **Two-step** badge beside everyone who has it, and a user's page shows since when."),
            SHOT("users-two-step.png", "Settings → Users with the Two-step badge"),

            H("Reset it for someone"),
            P("For a person who lost their phone and their recovery codes: open **Settings → Users**, the person, then **⋯ → Remove two-step verification**. This needs the `users:reset_mfa` permission, which organization admins hold. Their app and recovery codes stop working, and they sign in with their password alone; if it is required, they set it up again then. They are told by email. You can't reset your own this way: use **Turn off** in your profile."),
            P("When no administrator can sign in, reset it on the server itself:"),
            CODE("planner-server --reset-mfa admin@example.com"),
            P("Run it with the server's usual environment (the encryption key and database). It removes that person's second step, prints what it did and exits; a running server needs no restart."),

            H("What is recorded"),
            UL([
                "The audit log and the [events](events.html) `auth.mfa.enable`, `auth.mfa.disable`, `auth.mfa.reset`, `auth.mfa.recovery_codes.regenerate`, `auth.mfa.recovery_code.use` and `auth.mfa.policy.update` record each change; a sign-in records whether a code or a recovery code was used.",
                "The key your app holds is stored encrypted with the installation's encryption key, and recovery codes are stored only as hashes.",
                "A downloaded copy of your personal data says since when two-step verification is on, never the key or the codes.",
            ]),

            H("Troubleshooting"),
            TABLE(["Problem", "What to do"], [
                ["The right code is refused", "Check the phone's clock is set automatically. Codes depend on the time; the server accepts 30 seconds either side. Administrators: the **Server clock** system check warns when a server's own clock is off"],
                ["A code worked a moment ago and is refused now", "Each code signs in once. Wait for the app to show the next one"],
                ["\"The code wasn't given in time\"", "The sign-in waited more than five minutes, or five wrong codes were tried. Sign in again"],
                ["No two-step verification in the profile", "The account signs in only with single sign-on, where the identity provider does the second step"],
            ]),
        ])),
]
