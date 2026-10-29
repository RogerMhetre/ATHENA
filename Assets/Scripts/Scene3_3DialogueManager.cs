using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class LabEntranceDialogueManager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public TextMeshProUGUI dialogueText;

    [Header("Lab Objects")]
    public GameObject tapCard;
    public GameObject Enteringlab;

    [Header("Raj")]
    public GameObject mainNormal;
    public GameObject mainNormalTalking;
    public GameObject mainImpressed;
    public GameObject mainSerious;

    [Header("Rohan")]
    public GameObject rohanExcited;
    public GameObject rohanNormal;
    public GameObject rohanConfused;

    [Header("Simran")]
    public GameObject simranExcited;
    public GameObject simranId;
    public GameObject simranNormalTalking;
    public GameObject simranConcerned;
    public GameObject simranNormal;

    [Header("Stranger")]
    public GameObject strangerNormal;
    public GameObject strangerConfident;
    public GameObject strangerAnnoyed;

    [Header("Scene Transition")]
    public string nextSceneName = "Scene3.3b";

    private int dialogueIndex = 0;
    private bool isTransitioning = false;

    private readonly string[] dialogues =
    {
        "(It has been only a few weeks since the college inaugurated its brand-new Advanced Computing and Cyber Security Lab.)",
        "(The lab is located on the newly constructed third floor of the college building.)",
        "(Raj, Rohan and Simran arrive outside the laboratory carrying their project files.)",
        "Rohan: Broooo!!! Finallyyy!!! This is the new lab everyone's been talking about?",
        "Simran: Yesss!!! They inaugurated it just a few weeks ago.",
        "Raj: Damn… This place looks completely different from our old computer lab.",
        "Rohan: Look at those computersss!!! Brooo, these are way better than the systems downstairs.",
        "Simran: Obviously. The college spent a lot of money setting this lab up.",
        "Raj: And look at the security too.",
        "(Raj points toward the access-control scanner.)",
        "Rohan: Areee yeahhh… You actually need your ID card to enter.",
        "Simran: They said only authorized students and staff are allowed inside.",
        "Raj: Makes sense. There are expensive systems and sensitive college resources in here.",
        "Rohan: Sooo… who's got the ID card?",
        "Simran: I have mine.",
        "(Simran takes out her college ID card.)",
        "Simran: Okayyy, watch this.",
        "(She taps her ID card against the scanner.)",
        "SYSTEM: BEEP! — ACCESS GRANTED!",
        "(The electronic lock clicks open.)",
        "Rohan: Oooo fancyyy.",
        "Simran: Come onnn, let's go.",
        "(Simran opens the door.)",
        "(Raj and Rohan follow her inside.)"
    };

    private void Start()
    {
        dialogueIndex = 0;
        isTransitioning = false;

        if (dialogueText == null)
        {
            Debug.LogError("Dialogue Text is not assigned in the Inspector!");
            enabled = false;
            return;
        }

        UpdateDialogue();
    }

    private void Update()
    {
        if (isTransitioning)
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
                GoToNextScene();
            }
        }
    }

    private void FlipSprite(GameObject character, bool flip)
    {
        if (character == null)
            return;

        SpriteRenderer sr = character.GetComponent<SpriteRenderer>();

        if (sr != null)
            sr.flipX = flip;
    }

    private void UpdateDialogue()
    {
        if (dialogueText == null ||
            dialogueIndex < 0 ||
            dialogueIndex >= dialogues.Length)
            return;

        dialogueText.text = dialogues[dialogueIndex];

        // Reset sprite directions.
        FlipSprite(mainNormal, false);
        FlipSprite(mainImpressed, false);
        FlipSprite(mainSerious, false);

        FlipSprite(rohanExcited, true);
        FlipSprite(rohanNormal, true);
        FlipSprite(rohanConfused, false);

        FlipSprite(simranExcited, false);
        FlipSprite(simranNormalTalking, false);
        FlipSprite(simranConcerned, false);
        FlipSprite(simranNormal, false);
        FlipSprite(simranId, false);

        FlipSprite(strangerNormal, false);
        FlipSprite(strangerConfident, false);
        FlipSprite(strangerAnnoyed, false);

        // Hide all characters and special objects.
        SetActive(mainNormal, false);
        SetActive(mainImpressed, false);
        SetActive(mainSerious, false);
        SetActive(mainNormalTalking, false);

        SetActive(rohanExcited, false);
        SetActive(rohanNormal, false);
        SetActive(rohanConfused, false);

        SetActive(simranExcited, false);
        SetActive(simranNormalTalking, false);
        SetActive(simranConcerned, false);
        SetActive(simranNormal, false);
        SetActive(simranId, false);

        SetActive(strangerNormal, false);
        SetActive(strangerConfident, false);
        SetActive(strangerAnnoyed, false);

        SetActive(tapCard, false);
        SetActive(Enteringlab, false);

        // Display the appropriate characters for the current dialogue.
        switch (dialogueIndex)
        {
            case 0:
            case 1:
            case 2:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranNormalTalking, true);
                break;

            case 3:
                SetActive(mainImpressed, true);
                SetActive(rohanExcited, true);
                SetActive(simranExcited, true);
                break;

            case 4:
                SetActive(mainNormal, true);
                SetActive(rohanExcited, true);
                SetActive(simranNormalTalking, true);
                break;

            case 5:
                SetActive(mainNormalTalking, true);
                SetActive(rohanNormal, true);
                SetActive(simranExcited, true);
                FlipSprite(simranExcited, true);
                break;

            case 6:
                SetActive(mainImpressed, true);
                SetActive(rohanExcited, true);
                SetActive(simranExcited, true);
                break;

            case 7:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranNormalTalking, true);
                break;

            case 8:
            case 9:
                SetActive(mainNormalTalking, true);
                SetActive(rohanNormal, true);
                SetActive(simranNormal, true);
                FlipSprite(simranNormal, true);
                break;

            case 10:
                SetActive(mainNormal, true);
                SetActive(rohanExcited, true);
                SetActive(simranNormal, true);
                break;

            case 11:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranNormalTalking, true);
                break;

            case 12:
                SetActive(mainNormalTalking, true);
                SetActive(rohanNormal, true);
                SetActive(simranNormal, true);
                FlipSprite(simranNormal, true);
                break;

            case 13:
                SetActive(mainNormal, true);
                SetActive(rohanExcited, true);
                SetActive(simranNormal, true);
                break;

            case 14:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranNormalTalking, true);
                break;

            case 15:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranExcited, true);
                break;

            case 16:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranId, true);
                break;

            case 17:
            case 18:
            case 19:
                SetActive(tapCard, true);
                break;

            case 20:
                SetActive(mainNormal, true);
                SetActive(rohanExcited, true);
                SetActive(simranExcited, true);
                break;

            case 21:
                SetActive(mainNormal, true);
                SetActive(rohanNormal, true);
                SetActive(simranExcited, true);
                break;

            case 22:
            case 23:
                SetActive(Enteringlab, true);
                break;
        }
    }

    private void SetActive(GameObject obj, bool active)
    {
        if (obj != null)
            obj.SetActive(active);
    }

    private void GoToNextScene()
    {
        if (isTransitioning)
            return;

        if (!Application.CanStreamedLevelBeLoaded(nextSceneName))
        {
            Debug.LogError(
                "Cannot load scene '" + nextSceneName +
                "'. Check the scene name and Build Profiles Scene List."
            );
            return;
        }

        isTransitioning = true;

        Debug.Log("Loading next scene: " + nextSceneName);
        SceneManager.LoadScene(nextSceneName);
    }
}