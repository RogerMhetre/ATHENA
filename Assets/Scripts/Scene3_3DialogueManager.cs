using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class LabEntranceDialogueManager : MonoBehaviour
{
    public TextMeshProUGUI dialogueText;

    public GameObject tapCard;    
    public GameObject Enteringlab; 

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

    private int dialogueIndex = 0;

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

    };


    void Start()
    {
        UpdateDialogue();
    }


    void Update()
    {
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
                // Load the next scene after the final dialogue
                SceneManager.LoadScene("Scene3.3b");
            }
        }

        // Q = Previous dialogue
        if (Input.GetKeyDown(KeyCode.Q))
        {
            if (dialogueIndex > 0)
            {
                dialogueIndex--;
                UpdateDialogue();
            }
        }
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

        FlipSprite(rohanExcited, true);
        FlipSprite(rohanNormal, true);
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

        tapCard.SetActive(false);
        Enteringlab.SetActive(false);



       
        


        switch (dialogueIndex)
        {
            // =====================================
            // LAB INTRO
            // =====================================

            case 0:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;
            case 1:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;
            case 2:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;


            // =====================================
            // EXCITED LAB CONVERSATION
            // =====================================

            case 3:
                mainImpressed.SetActive(true);
                rohanExcited.SetActive(true);
                simranExcited.SetActive(true);
                break;

            case 4:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;

            case 5:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranExcited.SetActive(true);
                FlipSprite(simranExcited,true);
                break;

            case 6:
                mainImpressed.SetActive(true);
                rohanExcited.SetActive(true);
                simranExcited.SetActive(true);
                break;

            case 7:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;

            case 8:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(simranNormal,true);
                break;

            case 9:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(simranNormal,true);
                break;

            case 10:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                break;

            case 11:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;

            case 12:
                mainNormalTalking.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormal.SetActive(true);
                FlipSprite(simranNormal,true);
                break;

            case 13:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranNormal.SetActive(true);
                break;

            case 14:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranNormalTalking.SetActive(true);
                break;


            // =====================================
            // ID CARD
            // =====================================

            case 15:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranExcited.SetActive(true);
                break;
            case 16:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranId.SetActive(true);
                break;

            case 17:
                tapCard.SetActive(true);
                break;

            case 18:
                tapCard.SetActive(true);
                break;

            case 19:
                tapCard.SetActive(true);
                break;

            case 20:
                mainNormal.SetActive(true);
                rohanExcited.SetActive(true);
                simranExcited.SetActive(true);
                break;

            case 21:
                mainNormal.SetActive(true);
                rohanNormal.SetActive(true);
                simranExcited.SetActive(true);
                break;

            case 22:
                Enteringlab.SetActive(true);
                break;
            case 23:
                Enteringlab.SetActive(true);
                break;


        }

        
    }
}