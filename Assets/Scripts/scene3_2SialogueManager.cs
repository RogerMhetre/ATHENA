using TMPro;
using UnityEngine;
using System.Collections.Generic;

public class PhishingSceneDialogueManager : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    // Raj
    public GameObject mainNormal;
    public GameObject mainTalking;
    public GameObject mainSuspecious;

    // Rohan
    public GameObject rohanNormal;
    public GameObject rohanTalkingNormal;
    public GameObject rohanSerious;
    public GameObject rohanSeriousStand;


    // Simran
    public GameObject simranNormal;
    public GameObject simranNormalTalking;
    public GameObject simranShocked;
    public GameObject simranSeriousTalk;

    public GameObject simranSerious;

    // Fake Instagram Message
    public GameObject fakeInstagramMessage;

    private int dialogueIndex = 0;

    private class SceneSnapshot
    {
        public int dialogueIndex;
        public string dialogueText;
        public bool[] activeStates;
    }

    private Stack<SceneSnapshot> history = new Stack<SceneSnapshot>();
    private GameObject[] sceneObjects;

    string[] dialogues =
    {
        // 0
        "Rohan: Brooo!!! Finally college is overrr… My brain has stopped working completely.",

        // 1
        "Raj: Sameee broo!! I just wanna go home and sleep for like 10 hours.",

        // 2
        "Simran: You both are so lazyyy. We still have assignments to complete, remember?",

        // 3
        "Rohan: Assignment? What assignment? I don't remember anythinggg.",

        // 4
        "Raj: That's because you sleep through half the lectures.",

        // 5
        "Rohan: Areee brooo!! Sleep is also important for mental healthhh. ",

        // 6
        "Simran: Hahaaa yeah righttt.",

        // 7
        "Simran: Waittt… I just got a message on Funstagram.",

        // 8
        "Raj: What happened?",

        // 9
        "Simran: Guys!!! Someone's trying to hack my Funstagram account!!!",

        // 10
        "Rohan: Whaaattt??? Howww??",

        // 11
        "Simran: Look at this message!",

        // 12
        "(Simran shows the message to Raj and Rohan.)",

        // 13
        "Rohan: Ohhh damn!!! Your Funstagram account is gonna get locked!!!",

        // 14
        "Simran: I knowww!!! What should I do??",

        // 15
        "Rohan: Quickkk! Click the link and verify your account before the 30 minutes are over!",

        // 16
        "Raj: Waittt!!! Don't click it.",

        // 17
        "Rohan: Why brooo? It literally says the account will be locked.",

        // 18
        "Raj: That's exactly what is making me suspicious.",

        // 19
        "Simran: Suspicious?? But it looks like a Funstagram security alert!",

        // 20
        "Raj: Look carefully.",

        // 21
        "Rohan: What am I supposed to look at?",

        // 22
        "Raj: First, check the sender.",

        // 23
        "(Simran checks the sender.)",

        // 24
        "Simran: Hmm… the sender address looks kinda weird.",

        // 25
        "Raj: Exactly. Now look at the link.",

        // 26
        "Simran: secure-account-login.com...",

        // 27
        "Raj: Does that look like the official Funstagram website?",

        // 28
        "Simran: Umm… nooo.",

        // 29
        "Rohan: Ohhh waittt… So this could be fake?",

        // 30
        "Raj: Yess.",

        // 31
        "Raj: And look at the message again.",

        // 32
        "Simran: \"Your account will be permanently locked within 30 minutes.\"",

        // 33
        "Raj: That's creating panic and urgency. They're trying to make you act before you think.",

        // 34
        "Rohan: So they're basically scaring her into clicking the link?",

        // 35
        "Raj: Exactly.",

        // 36
        "Simran: But what if it actually IS real?",

        // 37
        "Raj: Then we don't need to click a random link to find out.",

        // 38
        "Rohan: Then how do we check?",

        // 39
        "Raj: Open the official Funstagram app separately and check your account there. Don't use the link from this message.",

        // 40
        "Simran: Ohhhh… I get it now.",

        // 41
        "Rohan: Damn brooo… This message almost got us.",

        // 42
        "Raj: That's the point.",

        // 43
        "Simran: Point?",

        // 44
        "Raj: The attacker doesn't need to hack your Funstagram account directly. They just need to convince you to give them access.",

        // 45
        "(Everyone looks at the suspicious message.)",

        // 46
        "Rohan: So this is some kind of cyber attack?",

        // 47
        "Raj: Yess. It's called Phishing.",

        // 48
        "MISSION"
    };


    void Start()
    {
        sceneObjects = new GameObject[]
        {
            mainNormal,
            mainTalking,
            mainSuspecious,
            rohanNormal,
            rohanTalkingNormal,
            rohanSerious,
            rohanSeriousStand,
            simranNormal,
            simranNormalTalking,
            simranShocked,
            simranSeriousTalk,
            simranSerious,
            fakeInstagramMessage
        };

        dialogueIndex = 0;
        history.Clear();
        UpdateDialogue();
    }


    void Update()
    {
        // E = Next dialogue
        if (Input.GetKeyDown(KeyCode.E))
        {
            if (dialogueIndex < dialogues.Length - 1)
            {
                SaveSnapshot();
                dialogueIndex++;
                UpdateDialogue();
            }
            else
            {
                Debug.Log("Phishing Scene Finished");
            }
        }

        // Q = Previous dialogue
        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousDialogue();
        }
    }


    void SaveSnapshot()
    {
        SceneSnapshot snapshot = new SceneSnapshot();

        snapshot.dialogueIndex = dialogueIndex;
        snapshot.dialogueText = dialogueText.text;
        snapshot.activeStates = new bool[sceneObjects.Length];

        for (int i = 0; i < sceneObjects.Length; i++)
        {
            snapshot.activeStates[i] = sceneObjects[i] != null && sceneObjects[i].activeSelf;
        }

        history.Push(snapshot);
    }


    void PreviousDialogue()
    {
        if (history.Count == 0)
            return;

        SceneSnapshot snapshot = history.Pop();

        dialogueIndex = snapshot.dialogueIndex;
        dialogueText.text = snapshot.dialogueText;

        for (int i = 0; i < sceneObjects.Length; i++)
        {
            if (sceneObjects[i] != null)
            {
                sceneObjects[i].SetActive(snapshot.activeStates[i]);
            }
        }
    }


    void UpdateDialogue()
    {
        dialogueText.text = dialogues[dialogueIndex];

        // Disable all characters
        mainNormal.SetActive(false);
        mainTalking.SetActive(false);
        mainSuspecious.SetActive(false);

        rohanNormal.SetActive(false);
        rohanTalkingNormal.SetActive(false);
        rohanSerious.SetActive(false);
        rohanSeriousStand.SetActive(false);

        simranNormal.SetActive(false);
        simranNormalTalking.SetActive(false);
        simranShocked.SetActive(false);
        simranSeriousTalk.SetActive(false);
        simranSerious.SetActive(false);

        // Hide message by default
        fakeInstagramMessage.SetActive(false);


        switch (dialogueIndex)
        {
            // -------------------------
            // OPENING CONVERSATION
            // -------------------------

            case 0:
                rohanTalkingNormal.SetActive(true);
                mainNormal.SetActive(true);
                simranNormal.SetActive(true);
                break;

            case 1:
                mainTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                break;

            case 2:
                mainNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);

                break;

            case 3:
                mainNormal.SetActive(true);
                rohanTalkingNormal.SetActive(true);
                simranNormal.SetActive(true);
                break;

            case 4:
                rohanNormal.SetActive(true);
                mainTalking.SetActive(true);
                simranNormal.SetActive(true);
                break;

            case 5:
                mainNormal.SetActive(true);
                simranNormal.SetActive(true);
                rohanTalkingNormal.SetActive(true);
                break;

            case 6:
                simranNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                mainNormal.SetActive(true);
                break;


            // -------------------------
            // SIMRAN GETS MESSAGE
            // -------------------------

            case 7:
                simranSeriousTalk.SetActive(true);
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);

                break;

             case 8:
            // Raj: What happened?
            mainTalking.SetActive(true);
            rohanNormal.SetActive(true);
            simranShocked.SetActive(true);
            break;


        case 9:
            // Simran: Someone is trying to hack me
            mainNormal.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);
            break;


        case 10:
            // Rohan: What? How?
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranShocked.SetActive(true);
            break;


        case 11:
            // Simran: Look at this message
            mainNormal.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranShocked.SetActive(true);
            break;


        case 12:
            // Message appears

            fakeInstagramMessage.SetActive(true);
            break;


        // =====================================
        // SERIOUS SITUATION STARTS
        // ALL THREE CHANGE EXPRESSIONS
        // =====================================

        case 13:
            // Rohan: Account will get locked
            mainSuspecious.SetActive(true);
            rohanSerious.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 14:
            // Simran: What should I do?
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 15:
            // Rohan: Click the link
            mainSuspecious.SetActive(true);
            rohanSerious.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 16:
            // Raj: DON'T CLICK IT
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 17:
            // Rohan: Why?
            mainNormal.SetActive(true);
            rohanSerious.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 18:
            // Raj: That's suspicious
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 19:
            // Simran: It looks real
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 20:
            // Raj: Look carefully
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 21:
            // Rohan: What should I look at?
            mainNormal.SetActive(true);
            rohanSerious.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 22:
            // Raj: Check the sender
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranShocked.SetActive(true);

            break;


        // =====================================
        // CHECKING THE MESSAGE
        // =====================================

        case 23:
            // Simran checks sender
            mainNormal.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 24:
            // Simran: Sender looks weird
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 25:
            // Raj: Look at link
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 26:
            // Simran reads link
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 27:
            // Raj asks if official
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 28:
            // Simran: No
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 29:
            // Rohan: Could be fake?
            mainSuspecious.SetActive(true);
            rohanSerious.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 30:
            // Raj: Yes
            mainTalking.SetActive(true);
            rohanSerious.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 31:
            // Raj: Look at message again
            mainTalking.SetActive(true);
            rohanSerious.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 32:
            // Simran reads 30 minute warning
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        // =====================================
        // RAJ EXPLAINS SOCIAL ENGINEERING
        // =====================================

        case 33:
            // Raj: Creating panic and urgency
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 34:
            // Rohan: Scaring her into clicking
            mainNormal.SetActive(true);
            rohanSerious.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 35:
            // Raj: Exactly
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 36:
            // Simran: What if it's real?
            mainSuspecious.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 37:
            // Raj: Don't click random link
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 38:
            // Rohan: How do we check?
            mainNormal.SetActive(true);
            rohanSerious.SetActive(true);
            simranSerious.SetActive(true);

            break;


        case 39:
            // Raj explains safe method
            mainTalking.SetActive(true);
            rohanSeriousStand.SetActive(true);
            simranSerious.SetActive(true);

            break;


        // =====================================
        // SITUATION CALMS DOWN
        // =====================================

        case 40:
            // Simran understands
            mainNormal.SetActive(true);
            rohanNormal.SetActive(true);
            simranSeriousTalk.SetActive(true);

            break;


        case 41:
            // Rohan: Message almost got us
            mainNormal.SetActive(true);
            rohanTalkingNormal.SetActive(true);
            simranNormal.SetActive(true);

            break;


        case 42:
            // Raj: That's the point
            mainTalking.SetActive(true);
            rohanNormal.SetActive(true);
            simranNormal.SetActive(true);

            break;


        case 43:
            // Simran: Point?
            mainNormal.SetActive(true);
            rohanNormal.SetActive(true);
            simranNormalTalking.SetActive(true);

            break;


        case 44:
            // Raj explains attacker
            mainTalking.SetActive(true);
            rohanNormal.SetActive(true);
            simranNormal.SetActive(true);

            break;


        case 45:
            // Everyone looks at message
            fakeInstagramMessage.SetActive(true);

            break;


        case 46:
            // Rohan: Cyber attack?
            mainNormal.SetActive(true);
            rohanSerious.SetActive(true);
            simranShocked.SetActive(true);

            break;


        case 47:
            // Raj: It's called Phishing
            mainTalking.SetActive(true);
            rohanSerious.SetActive(true);
            simranSerious.SetActive(true);

            break;


        // =====================================
        // MISSION
        // =====================================

        case 48:
            mainNormal.SetActive(true);
            rohanNormal.SetActive(true);
            simranNormal.SetActive(true);


            break;
    }
}
}