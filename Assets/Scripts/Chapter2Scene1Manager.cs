using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public class Chapter2Scene1Manager : MonoBehaviour
{
    public GameObject stretching;
    public GameObject normal;
    public GameObject packing;

    public GameObject dialogueBox;
    public TextMeshProUGUI dialogueText;

    public GameObject fadePanel;

    private int sceneStep = 0;

    void Start()
    {
        // Starting state
        stretching.SetActive(true);
        normal.SetActive(false);
        packing.SetActive(false);

        dialogueBox.SetActive(false);

        // Fade panel starts invisible
        fadePanel.SetActive(true);
    }

   
void Update()
{
    if (Input.GetKeyDown(KeyCode.E))
    {
        if (sceneStep == 0)
        {
            // Stretching → Normal
            stretching.SetActive(false);
            normal.SetActive(true);

            dialogueBox.SetActive(true);

            dialogueText.text =
                "Raj :What a wonderful night! Yesterday I learnt about the CIA Triad. " +
                "Raj :That mysterious figure ATHENA was really interesting. " +
                "Raj :I wish to see her again and learn new things.";

            sceneStep = 1;
        }
        else if (sceneStep == 1)
        {
            StartCoroutine(ChangeToPacking());

            sceneStep = 2;
        }
        else if (sceneStep == 2)
        {
            UnityEngine.SceneManagement.SceneManager.LoadScene("Ch2_scene2");
        }
    }
}

IEnumerator ChangeToPacking()
{
    CanvasGroup fade = fadePanel.GetComponent<CanvasGroup>();

    // Start transparent
    fade.alpha = 0f;

    // Fade to black
    while (fade.alpha < 1f)
    {
        fade.alpha += Time.deltaTime * 2f;
        yield return null;
    }

    fade.alpha = 1f;

    // Change character while screen is black
    normal.SetActive(false);
    packing.SetActive(true);

    dialogueText.text =
        "Raj :Now I should leave for college. I'm getting late.";

    dialogueBox.SetActive(true);

    // Fade back in
    while (fade.alpha > 0f)
    {
        fade.alpha -= Time.deltaTime * 2f;
        yield return null;
    }

    fade.alpha = 0f;
}
}