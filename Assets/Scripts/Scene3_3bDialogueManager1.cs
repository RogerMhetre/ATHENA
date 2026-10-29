using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class LabEntranceDialogueManagera : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    [Header("Tailgating Mission")]
    public MissionLauncher missionLauncher;
    public GameObject startMissionButton;

    private bool missionStarted = false;
    private bool missionButtonShown = false;

        

    // =========================
    // RAJ
    // =========================
    public GameObject mainNormal;
    public GameObject mainNormalTalking;
    public GameObject mainImpressed;
    public GameObject mainSerious;

    // =========================
    // ROHAN
    // =========================
    public GameObject rohanExcited;
    public GameObject rohanNormal;
    public GameObject rohanConfused;

    // =========================
    // SIMRAN
    // =========================
    public GameObject simranExcited;
    public GameObject simranId;
    public GameObject simranNormalTalking;
    public GameObject simranConcerned;
    public GameObject simranNormal;


    // =========================
    // STRANGER
    // =========================
    public GameObject strangerNormal;
    public GameObject strangerConfident;
    public GameObject strangerAnnoyed;

    private int dialogueIndex = 24;

    string[] dialogues =
    {
        // 0
        "(It has been only a few weeks since the college inaugurated its brand-new Advanced Computing and Cyber Security Lab.)",

        // 1
        "(The lab is located on the newly constructed third floor of the college building.)",

        // 2
        "(Raj, Rohan and Simran arrive outside the laboratory carrying their project files.)",

        // 3
        "Rohan: Broooo!!! Finallyyy!!! This is the new lab everyone's been talking about?",

        // 4
        "Simran: Yesss!!! They inaugurated it just a few weeks ago.",

        // 5
        "Raj: Damn… This place looks completely different from our old computer lab.",

        // 6
        "Rohan: Look at those computersss!!! Brooo, these are way better than the systems downstairs.",

        // 7
        "Simran: Obviously. The college spent a lot of money setting this lab up.",

        // 8
        "Raj: And look at the security too.",

        // 9
        "(Raj points toward the access-control scanner.)",

        // 10
        "Rohan: Areee yeahhh… You actually need your ID card to enter.",

        // 11
        "Simran: They said only authorized students and staff are allowed inside.",

        // 12
        "Raj: Makes sense. There are expensive systems and sensitive college resources in here.",

        // 13
        "Rohan: Sooo… who's got the ID card?",

        // 14
        "Simran: I have mine.",

        // 15
        "(Simran takes out her college ID card.)",

        // 16
        "Simran: Okayyy, watch this.",

        // 17
        "(She taps her ID card against the scanner.)",

        // 18
        "SYSTEM: BEEP! — ACCESS GRANTED!",

        // 19
        "(The electronic lock clicks open.)",

        // 20
        "Rohan: Oooo fancyyy.",

        // 21
        "Simran: Come onnn, let's go.",

        // 22
        "(Simran opens the door.)",

        // 23
        "(Raj and Rohan follow her inside.)",

        // 24
        "(Just as the door begins closing behind them, an unfamiliar man suddenly approaches carrying a laptop bag.)",

        // 25
        "Stranger: Heyyy! Wait! Hold the door please!",

        // 26
        "(Rohan immediately turns around and reaches toward the door.)",

        // 27
        "Rohan: Yeah yeah, sure bro—",

        // 28
        "Raj: WAIT!!!",

        // 29
        "Rohan: What happened??",

        // 30
        "Raj: Do you know him?",

        // 31
        "Rohan: Umm… no.",

        // 32
        "Raj: Then why are you opening a restricted laboratory for him?",

        // 33
        "Stranger: Arre brooo, don't worry. I'm from the IT department.",

        // 34
        "Simran: IT department?",

        // 35
        "Stranger: Yeah. I just need to check one of the computers inside.",

        // 36
        "Rohan: Ohhh… Then he's probably allowed, right?",

        // 37
        "Raj: Probably?",

        // 38
        "Rohan: I mean… he said he's from IT.",

        // 39
        "Raj: That's not verification.",

        // 40
        "Stranger: Guys, seriously, I'm just here for a small technical check. Hold the door for me.",

        // 41
        "Raj: Do you have your staff ID or access card?",

        // 42
        "(The stranger pauses.)",

        // 43
        "Stranger: Uhh… I forgot it today.",

        // 44
        "Simran: You forgot your ID card?",

        // 45
        "Stranger: Yeah. It happens.",

        // 46
        "Rohan: Maybe he really works here.",

        // 47
        "Raj: Maybe.",

        // 48
        "Raj: But we don't know that.",

        // 49
        "Stranger: Bro, why are you making this complicated? I'm from the IT department.",

        // 50
        "Raj: If you're authorized to enter this lab, security can verify you.",

        // 51
        "Stranger: I'm already late. I don't have time to go downstairs.",

        // 52
        "Raj: That's not our responsibility.",

        // 53
        "Rohan: Rajhh…",

        // 54
        "Raj: Rohan, look at the notice.",

        // 55
        "(Rohan looks toward the sign beside the door.)",

        // 56
        "Rohan: Ohhh…",

        // 57
        "Simran: And he doesn't have one.",

        // 58
        "Raj: Exactly.",

        // 59
        "Stranger: Come on guys, just hold the door. I'll be inside for two minutes.",

        // 60
        "Raj: No.",

        // 61
        "Stranger: Seriously?",

        // 62
        "Raj: If you're authorized, use your own access card or get the security staff to verify your access.",

        // 63
        "Stranger: Fine. Forget it.",

        // 64
        "(The stranger turns around and walks away.)",

        // 65
        "(Raj watches him leave.)",

        // 66
        "Rohan: Broooo…",

        // 67
        "Raj: What?",

        // 68
        "Rohan: I was literally about to let him inside.",

        // 69
        "Simran: Same honestly.",

        // 70
        "Raj: That's why these attacks work.",

        // 71
        "Rohan: But he looked completely normal.",

        // 72
        "Raj: That's the point.",

        // 73
        "Simran: He didn't look like a hacker or anything.",

        // 74
        "Raj: An attacker doesn't have to look suspicious.",

        // 75
        "Raj: Sometimes all they need is a believable story and someone willing to open the door.",

        // 76
        "(Raj looks at the access-control system.)",

        // 77
        "Raj: Imagine if we had let him inside.",

        // 78
        "Simran: He could've accessed the lab computers.",

        // 79
        "Rohan: Or connected something to the network.",

        // 80
        "Raj: Exactly.",

        // 81
        "Raj: And because we opened the door for him, he would have bypassed the access-control system without ever using his own ID.",

        // 82
        "(The three friends look at each other.)",

        // 83
        "Rohan: Damn…",

        // 84
        "Simran: So we almost let an unauthorized person into the new lab.",

        // 85
        "Raj: Yep.",

        // 86
        "(The camera slowly focuses on the AUTHORIZED PERSONNEL ONLY sign.)",

        // 87
        "MISSION"
    };


    void Start()
    {
        missionStarted = false;
        missionButtonShown = false;

        if (startMissionButton != null)
        {
            startMissionButton.SetActive(false);

            Button button = startMissionButton.GetComponent<Button>();
            if (button != null)
            {
                button.onClick.RemoveListener(StartTailgatingMission);
                button.onClick.AddListener(StartTailgatingMission);
            }
            else
            {
                Debug.LogError(
                    "Start Mission Button needs a Unity UI Button component.");
            }
        }
        else
        {
            Debug.LogError(
                "Start Mission Button is not assigned in the Inspector.");
        }

        if (missionLauncher == null)
            missionLauncher = FindObjectOfType<MissionLauncher>();

        if (missionLauncher == null)
            Debug.LogError(
                "MissionLauncher was not found. Assign it in the Inspector.");

        UpdateDialogue();
    }

void Update()
{
    // Stop dialogue input once the mission button is shown
    // or the mission starts.
    if (missionButtonShown || missionStarted)
        return;

    // W = Previous dialogue
    if (Input.GetKeyDown(KeyCode.W))
    {
        if (dialogueIndex > 0)
        {
            dialogueIndex--;
            UpdateDialogue();
        }

        return;
    }

    // E = Next dialogue
    if (Input.GetKeyDown(KeyCode.E))
    {
        if (dialogueIndex < dialogues.Length - 1)
        {
            dialogueIndex++;
            UpdateDialogue();
        }
        else
        {
            ShowTailgatingMissionButton();
        }
    }
}
    private void ShowTailgatingMissionButton()
    {
        missionButtonShown = true;

        if (dialogueText != null)
        {
            dialogueText.text =
                "Raj: We stopped an unauthorized person from entering the lab. " +
                "Click below to start the Tailgating mission!";
        }

        if (startMissionButton != null)
            startMissionButton.SetActive(true);

        Debug.Log("Tailgating mission button shown.");
    }

    public void StartTailgatingMission()
    {
        if (missionStarted)
            return;

        if (missionLauncher == null)
            missionLauncher = FindObjectOfType<MissionLauncher>();

        if (missionLauncher == null)
        {
            Debug.LogError(
                "No MissionLauncher found. Assign one in the Inspector.");
            return;
        }

        missionStarted = true;

        if (startMissionButton != null)
            startMissionButton.SetActive(false);

        missionLauncher.LaunchTailgatingMission();
    }


    void FlipSprite(GameObject character, bool flip)
{
    SpriteRenderer sr = character.GetComponent<SpriteRenderer>();

    if (sr != null)
    {
        sr.flipX = flip;
    }
}


    void UpdateDialogue()
    {
        dialogueText.text = dialogues[dialogueIndex];

        // Reset all sprite directions
        FlipSprite(mainNormal, false);
        FlipSprite(mainImpressed, false);
        FlipSprite(mainSerious, false);

        FlipSprite(rohanExcited, false);
        FlipSprite(rohanNormal, false);
        FlipSprite(rohanConfused, false);

        FlipSprite(simranExcited, false);
        FlipSprite(simranNormalTalking, false);
        FlipSprite(simranConcerned, false);

        FlipSprite(strangerNormal, false);
        FlipSprite(strangerConfident, false);
        FlipSprite(strangerAnnoyed, false);

        // ==========================================
        // DISABLE ALL EXPRESSIONS
        // ==========================================

        

        mainNormal.SetActive(false);
        mainImpressed.SetActive(false);
        mainSerious.SetActive(false);
        mainNormalTalking.SetActive(false);

        rohanExcited.SetActive(false);
        rohanNormal.SetActive(false);
        rohanConfused.SetActive(false);

        simranExcited.SetActive(false);
        simranNormalTalking.SetActive(false);
        simranConcerned.SetActive(false);
        simranNormal.SetActive(false);
        simranId.SetActive(false);

        strangerNormal.SetActive(false);
        strangerConfident.SetActive(false);
        strangerAnnoyed.SetActive(false);

        



       
        


        switch (dialogueIndex)
        {
            // =====================================
            // LAB INTRO
            // =====================================

            
                
            // case 20:
            //     mainNormal.SetActive(true);
            //     rohanExcited.SetActive(true);
            //     simranExcited.SetActive(true);
            //     FlipSprite(rohanExcited,true);
            //     break;

            // case 21:
            //     mainNormal.SetActive(true);
            //     rohanNormal.SetActive(true);
            //     simranExcited.SetActive(true);
            //     FlipSprite(rohanNormal,true);
            //     break;

            // case 22:
            //     mainNormal.SetActive(true);
            //     rohanNormal.SetActive(true);
            //     simranNormal.SetActive(true);
            //     FlipSprite(rohanNormal,true);
            //     break;
            // case 23:
            //     mainNormal.SetActive(true);
            //     rohanNormal.SetActive(true);
            //     simranNormal.SetActive(true);
            //     FlipSprite(rohanNormal,true);
            //     break;


            // =====================================
            // STRANGER ARRIVES
            // =====================================

            case 24:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                strangerNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                
                break;

            case 25:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                strangerNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                
                break;

            case 26:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                strangerNormal.SetActive(true);
                
                break;

            case 27:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                
                break;

            case 28:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                
                
                break;

            case 29:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                
                break;

            case 30:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                break;

            case 31:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;

            case 32:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                break;


            // =====================================
            // STRANGER CLAIMS IT DEPARTMENT
            // =====================================

            case 33:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                break;

            case 34:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                strangerConfident.SetActive(true);
                break;

            case 35:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                break;

            case 36:
                mainSerious.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 37:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;

            case 38:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 39:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                break;


            // =====================================
            // RAJ ASKS FOR ID
            // =====================================

            case 40:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                break;
            case 41:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                break;
            case 42:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                break;

            case 43:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                break;

            case 44:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                strangerAnnoyed.SetActive(true);
                break;

            case 45:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                break;

            case 46:
                mainSerious.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 47:
                mainNormalTalking.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 48:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                break;


            // =====================================
            // RAJ REFUSES ENTRY
            // =====================================

            case 49:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                break;
            case 50:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                break;
            case 51:
                mainSerious.SetActive(true);
                rohanConfused.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                break;
            case 52:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                break;

            case 53:
                mainSerious.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 54:
                mainSerious.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 55:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 56:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 57:
                mainSerious.SetActive(true);
                rohanExcited.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 58:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;


            // =====================================
            // STRANGER LEAVES
            // =====================================

            case 59:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerConfident.SetActive(true);
                
                break;
            case 60:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 61:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerNormal.SetActive(true);
                
                break;
            case 62:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
                

            case 63:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                
                break;
            case 64:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                strangerAnnoyed.SetActive(true);
                
                break;
            case 65:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranConcerned.SetActive(true);
                
                break;


            // =====================================
            // AFTER STRANGER LEAVES
            // =====================================

            case 66:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 67:
                mainNormalTalking.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 68:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 69:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormalTalking.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;

            case 70:
                mainNormalTalking.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 71:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 72:
                mainNormalTalking.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 73:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormalTalking.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 74:
                mainNormalTalking.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 75:
                mainNormalTalking.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                
                break;


            // =====================================
            // REALIZATION
            // =====================================

            case 76:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                FlipSprite(mainNormal,true);
                break;
            case 77:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 78:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 79:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 80:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 81:
                mainSerious.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;

            case 82:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 83:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanExcited,true);
                break;
            case 84:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
            case 85:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(rohanNormal,true);
                break;
                

            case 86:
                
                
            case 87:
                
                break;
        }
    }
}