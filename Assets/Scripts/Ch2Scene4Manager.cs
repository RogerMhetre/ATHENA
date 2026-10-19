using System.Collections;
using TMPro;
using UnityEngine;

public class Ch2Scene4Manager : MonoBehaviour
{
    [Header("Dialogue UI")]
    public TMP_Text dialogueText;
    public GameObject fadePanel;

    [Header("Backgrounds")]
    public GameObject scene4BG;
    public GameObject bedroomBG;
    public GameObject pendriveInserting;
    public GameObject rajRohanHappy;
    public GameObject rajRohanTerrified;

    [Header("Rohan Sprites")]
    public GameObject rohanNormal;
    public GameObject rohanTalking;
    public GameObject rohanHoldingPendrive;

    [Header("Raj Sprites")]
    public GameObject rajNormal;
    public GameObject rajTalking;
    public GameObject rajHappy;

    private int dialogueIndex = 0;
    private CanvasGroup fadeCanvasGroup;

    void Start()
    {
        // ==========================================
        // FADE PANEL
        // ==========================================

        fadeCanvasGroup = fadePanel.GetComponent<CanvasGroup>();

        if (fadeCanvasGroup == null)
        {
            fadeCanvasGroup = fadePanel.AddComponent<CanvasGroup>();
        }

        fadeCanvasGroup.alpha = 0f;
        fadePanel.SetActive(true);

        // ==========================================
        // BACKGROUNDS
        // ==========================================

        scene4BG.SetActive(true);
        bedroomBG.SetActive(false);
        pendriveInserting.SetActive(false);
        rajRohanHappy.SetActive(false);
        rajRohanTerrified.SetActive(false);

        // ==========================================
        // CHARACTER SPRITES
        // ==========================================

        rohanNormal.SetActive(false);
        rohanTalking.SetActive(false);
        rohanHoldingPendrive.SetActive(false);

        rajNormal.SetActive(false);
        rajTalking.SetActive(false);
        rajHappy.SetActive(false);

        // ==========================================
        // FIRST DIALOGUE
        // ==========================================

        dialogueText.text = "Namaste Aunty!! Is user home ?";
    }

    void Update(){
        if (Input.GetKeyDown(KeyCode.E))
        {
            NextDialogue();
        }

        if (Input.GetKeyDown(KeyCode.Q))
        {
            PreviousDialogue();
        }
    }

    void PreviousDialogue(){
        if (dialogueIndex <= 0)
            return;

        StopAllCoroutines();

        dialogueIndex--;

        // Reset the fade panel
        fadeCanvasGroup.alpha = 0f;

        // Reset all backgrounds
        scene4BG.SetActive(false);
        bedroomBG.SetActive(false);
        pendriveInserting.SetActive(false);
        rajRohanHappy.SetActive(false);
        rajRohanTerrified.SetActive(false);

        // Reset all character sprites
        HideAllCharacters();

        // Restore the correct dialogue and scene
        RestoreDialogue();
    }

    void NextDialogue()
    {
        dialogueIndex++;

        // Hide all character sprites
        HideAllCharacters();

        switch (dialogueIndex)
        {
            // ==========================================
            // MOM + FRIEND
            // ==========================================

            case 1:
                dialogueText.text =
                    "Namaste Betaa!! User is in his room go and meet him";
                break;

            case 2:
                dialogueText.text =
                    "Sure Aunty....Thank you";
                break;

            // ==========================================
            // FRIEND ENTERS ROHAN'S ROOM
            // ==========================================

            case 3:
                scene4BG.SetActive(false);
                bedroomBG.SetActive(true);

                // Both characters standing normally
                rohanNormal.SetActive(true);
                rajNormal.SetActive(true);

                dialogueText.text = "";
                break;

            // ==========================================
            // ROHAN TALKS
            // ==========================================

            case 4:
                rohanNormal.SetActive(false);

                rohanTalking.SetActive(true);
                rajNormal.SetActive(true);

                dialogueText.text =
                    "Heyyy broooo look what I broughtttt for youuuu";
                break;

            // ==========================================
            // RAJ TALKS
            // ==========================================

            case 5:
                rohanTalking.SetActive(false);

                rohanNormal.SetActive(true);
                rajTalking.SetActive(true);

                dialogueText.text =
                    "Ohh damnnn surprise???? Show";
                break;

            // ==========================================
            // ROHAN SHOWS PENDRIVE
            // ==========================================

            case 6:
                rohanNormal.SetActive(false);
                rajTalking.SetActive(false);

                rohanHoldingPendrive.SetActive(true);
                rajNormal.SetActive(true);

                dialogueText.text =
                    "Look I have the GTA Fan Andreas in it";
                break;

            // ==========================================
            // RAJ HAPPY
            // ==========================================

            case 7:
                rohanHoldingPendrive.SetActive(false);
                rajNormal.SetActive(false);

                rohanNormal.SetActive(true);
                rajHappy.SetActive(true);

                dialogueText.text =
                    "Whatttt????? Damnnss Thankss vroo letss install it here";
                break;

            // ==========================================
            // PENDRIVE INSERTING
            // ==========================================

            case 8:
                HideAllCharacters();

                bedroomBG.SetActive(false);
                pendriveInserting.SetActive(true);

                dialogueText.text = "";
                break;

            // ==========================================
            // GAME WORKING
            // ==========================================

            case 9:
                pendriveInserting.SetActive(false);
                rajRohanHappy.SetActive(true);

                dialogueText.text =
                    "Damnn brooo!!! This game is actually workinggg...." +
                    "Cant believe I have Gta Fan Andreas working on my laptop";
                break;

            // ==========================================
            // FRIEND REACTS
            // ==========================================

            case 10:
                dialogueText.text =
                    "Ahh yesss damnn brooo its so niceee!!!!!!!!!!!!!!!!!!!";
                break;

            // ==========================================
            // FADE TO BLACK
            // THEN TERRIFIED BACKGROUND
            // ==========================================

            case 11:
                StartCoroutine(FadeToTerrifiedScene());
                break;

            // ==========================================
            // FRIEND REACTION
            // ==========================================

            case 12:
                dialogueText.text =
                    "This didnt happened wid meee";
                break;

            // ==========================================
            // ROHAN REALIZES VIRUS
            // ==========================================

            case 13:
                dialogueText.text =
                    "Ahhh ig my laptop is infected wid viruss ahhh !!!";
                break;

            // ==========================================
            // END
            // ==========================================

            case 14:
                dialogueText.text = "";
                break;
        }
    }
    // ==========================================
    // RESTORE DIALOGUE FOR BACKWARD NAVIGATION
    // ==========================================

    void RestoreDialogue()
    {
        // Hide all characters
        HideAllCharacters();

        // Reset backgrounds
        scene4BG.SetActive(false);
        bedroomBG.SetActive(false);
        pendriveInserting.SetActive(false);
        rajRohanHappy.SetActive(false);
        rajRohanTerrified.SetActive(false);

        switch (dialogueIndex)
        {
            case 0:
                scene4BG.SetActive(true);
                dialogueText.text = "Namaste Aunty!! Is user home ?";
                break;

            case 1:
                scene4BG.SetActive(true);
                dialogueText.text =
                    "Namaste Betaa!! User is in his room go and meet him";
                break;

            case 2:
                scene4BG.SetActive(true);
                dialogueText.text = "Sure Aunty....Thank you";
                break;

            case 3:
                bedroomBG.SetActive(true);
                rohanNormal.SetActive(true);
                rajNormal.SetActive(true);
                dialogueText.text = "";
                break;

            case 4:
                bedroomBG.SetActive(true);
                rohanTalking.SetActive(true);
                rajNormal.SetActive(true);
                dialogueText.text =
                    "Heyyy broooo look what I broughtttt for youuuu";
                break;

            case 5:
                bedroomBG.SetActive(true);
                rohanNormal.SetActive(true);
                rajTalking.SetActive(true);
                dialogueText.text = "Ohh damnnn surprise???? Show";
                break;

            case 6:
                bedroomBG.SetActive(true);
                rohanHoldingPendrive.SetActive(true);
                rajNormal.SetActive(true);
                dialogueText.text = "Look I have the GTA Fan Andreas in it";
                break;

            case 7:
                bedroomBG.SetActive(true);
                rohanNormal.SetActive(true);
                rajHappy.SetActive(true);
                dialogueText.text =
                    "Whatttt????? Damnnss Thankss vroo letss install it here";
                break;

            case 8:
                pendriveInserting.SetActive(true);
                dialogueText.text = "";
                break;

            case 9:
                rajRohanHappy.SetActive(true);
                dialogueText.text =
                    "Damnn brooo!!! This game is actually workinggg...." +
                    "Cant believe I have Gta Fan Andreas working on my laptop";
                break;

            case 10:
                rajRohanHappy.SetActive(true);
                dialogueText.text =
                    "Ahh yesss damnn brooo its so niceee!!!!!!!!!!!!!!!!!!!";
                break;

            case 11:
                rajRohanTerrified.SetActive(true);
                dialogueText.text =
                    "Aaiilaa!!! What is this!!! What is Happeing???";
                break;

            case 12:
                rajRohanTerrified.SetActive(true);
                dialogueText.text = "This didnt happened wid meee";
                break;

            case 13:
                rajRohanTerrified.SetActive(true);
                dialogueText.text =
                    "Ahhh ig my laptop is infected wid viruss ahhh !!!";
                break;

            case 14:
                rajRohanTerrified.SetActive(true);
                dialogueText.text = "";
                break;
        }
    }

    // ==========================================
    // FADE TO TERRIFIED SCENE
    // ==========================================

    IEnumerator FadeToTerrifiedScene()
    {
        // Make sure dialogue disappears during fade
        dialogueText.text = "";

        // Fade to black
        yield return StartCoroutine(Fade(0f, 1f, 0.7f));

        // Switch background
        rajRohanHappy.SetActive(false);
        rajRohanTerrified.SetActive(true);

        // Small pause while screen is black
        yield return new WaitForSeconds(0.2f);

        // Show Aaiilaa dialogue
        dialogueText.text =
            "Aaiilaa!!! What is this!!! What is Happeing???";

        // Fade back into scene
        yield return StartCoroutine(Fade(1f, 0f, 0.7f));
    }

    // ==========================================
    // FADE FUNCTION
    // ==========================================

    IEnumerator Fade(float startAlpha, float endAlpha, float duration)
    {
        float elapsed = 0f;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;

            float alpha = Mathf.Lerp(
                startAlpha,
                endAlpha,
                elapsed / duration
            );

            fadeCanvasGroup.alpha = alpha;

            yield return null;
        }

        fadeCanvasGroup.alpha = endAlpha;
    }

    // ==========================================
    // HIDE ALL CHARACTERS
    // ==========================================

    void HideAllCharacters()
    {
        rohanNormal.SetActive(false);
        rohanTalking.SetActive(false);
        rohanHoldingPendrive.SetActive(false);

        rajNormal.SetActive(false);
        rajTalking.SetActive(false);
        rajHappy.SetActive(false);
    }
}