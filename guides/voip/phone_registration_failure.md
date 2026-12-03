# Phone Registration Failure

## Purpose

Use this guide when a user's phone or VoIP endpoint cannot successfully register with the communication service.

## Symptoms

- Phone shows offline
- User cannot make calls
- User cannot receive calls
- Registration repeatedly fails
- VOIP-503 error appears

## Expected Behavior

The device should authenticate and maintain an active registration with the VoIP service.

## Diagnostic Checks

### 1. Confirm Scope

Determine whether the issue affects:

- One user
- One office
- Multiple customers
- All VoIP users

### 2. Verify User Configuration

Confirm:

- User is active
- Phone number is assigned
- VoIP service is enabled
- Device configuration is correct

### 3. Verify Network Connectivity

Check whether the device has normal network connectivity.

### 4. Review SIP Registration

Confirm whether registration attempts reach the provider.

Capture:

- Timestamp
- Registration status
- Error code

### 5. Check Firewall Conditions

Determine whether required VoIP traffic may be blocked.

## Recovery Options

- Refresh device registration
- Correct user configuration
- Correct network configuration
- Restart affected endpoint
- Re-authenticate service when appropriate

## Do Not

Do not recommend disabling security controls simply to test connectivity.

## Escalate When

Escalate when:

- Multiple users fail registration
- Provider errors persist
- Correct configuration still fails
- Network or infrastructure investigation is required

## Engineering Handoff

Include:

- User/account
- Phone number
- Device
- Timestamp
- Error code
- Network conditions
- Reproduction steps
